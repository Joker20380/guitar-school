"""Install the verified Phoenix Song December source bundle on its dedicated host."""

import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
from datetime import datetime, timezone


ROOT = Path("/opt/apps/guitar-school")
BACKUP = ROOT / "backups/december-20261218"
RELEASE = BACKUP / "release"
os.chdir(ROOT)
os.umask(0o077)
manifest = json.loads((BACKUP / "install-manifest.json").read_text())
lock = (BACKUP / "install.lock").open("a")
fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def container(name):
    result = json.loads(subprocess.check_output(["docker", "inspect", name]))[0]
    return {"id": result["Id"], "image": result["Image"], "started": result["State"]["StartedAt"]}


def verify_files(version, directory):
    for name, hashes in manifest["files"].items():
        relative = Path(name)
        if relative.is_absolute() or ".." in relative.parts or not relative.parts:
            raise RuntimeError("Invalid release path")
        path = directory / relative
        if path.is_symlink() or digest(path) != hashes[version]:
            raise RuntimeError("Unexpected source: " + name)


def write_atomic(path, data, mode):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".december-install-tmp")
    with temporary.open("xb") as output:
        output.write(data)
        output.flush()
        os.fsync(output.fileno())
    temporary.chmod(mode)
    os.replace(temporary, path)


for name in ("installed.json", "source-before.tar.gz", "database-before.dump", "data-before.json"):
    if (BACKUP / name).exists():
        raise RuntimeError("Existing snapshot or installation; inspect before retrying")
verify_files("before", ROOT)
verify_files("after", RELEASE)
marker = json.loads((ROOT / ".phoenix-deployment.json").read_text())
if marker["source_sha"] != manifest["previous_source_sha"]:
    raise RuntimeError("Deployment predecessor changed")
web_before = container("guitar_school_web")
database_before = container("guitar_school_db")
if web_before["image"] != manifest["image_id"]:
    raise RuntimeError("School dependency image changed")
if shutil.disk_usage(ROOT).free < 1024 * 1024 * 1024:
    raise RuntimeError("Insufficient space for private backups")
environment_before = digest(ROOT / ".env")
(BACKUP / "prestate.json").write_text(json.dumps({
    "web": web_before, "database": database_before, "environment_sha256": environment_before,
}, indent=2))
log = (BACKUP / "operations.log").open("a")


def run(arguments):
    subprocess.run(arguments, check=True, stdout=log, stderr=log, timeout=300)


def manage(*arguments):
    run(["docker", "compose", "run", "--rm", "--no-deps", "--entrypoint", "python", "web", "manage.py", *arguments])


stopped = False
snapshotted = False
opened = False
try:
    run(["docker", "compose", "stop", "web"])
    stopped = True
    verify_files("before", ROOT)
    with tarfile.open(BACKUP / "source-before.tar.gz", "w:gz") as archive:
        for name in [*manifest["files"], ".phoenix-deployment.json", "staticfiles"]:
            if (ROOT / name).exists():
                archive.add(ROOT / name, arcname=name)
    snapshotted = True
    with (BACKUP / "database-before.dump").open("xb") as output:
        subprocess.run([
            "docker", "compose", "exec", "-T", "db", "sh", "-c",
            'pg_dump -U "$POSTGRES_USER" -d "$POSTGRES_DB" -Fc',
        ], check=True, stdout=output, stderr=log, timeout=300)
    with (BACKUP / "database-before.dump").open("rb") as source:
        subprocess.run(["docker", "compose", "exec", "-T", "db", "pg_restore", "-l"],
                       stdin=source, stdout=log, stderr=log, check=True, timeout=120)
    manage("check_data_integrity", "--save", "/app/backups/december-20261218/data-before.json")
    for name in manifest["files"]:
        destination = ROOT / name
        mode = destination.stat().st_mode & 0o777 if destination.is_file() else 0o644
        write_atomic(destination, (RELEASE / name).read_bytes(), mode)
    verify_files("after", ROOT)
    manage("check")
    manage("migrate", "--noinput")
    manage("check_data_integrity", "--verify", "/app/backups/december-20261218/data-before.json")
    manage("collectstatic", "--noinput")
    if digest(ROOT / ".env") != environment_before or container("guitar_school_db") != database_before:
        raise RuntimeError("Environment or database container changed")
    next_marker = {
        "source_sha": manifest["source_sha"], "image_id": manifest["image_id"],
        "published_at": datetime.now(timezone.utc).isoformat(),
        "previous_source_sha": manifest["previous_source_sha"],
    }
    write_atomic(ROOT / ".phoenix-deployment.json", json.dumps(next_marker).encode(), 0o644)
    run(["docker", "compose", "up", "-d", "--no-deps", "--no-build", "web"])
    opened = True
    run(["docker", "exec", "guitar_school_web", "python", "manage.py", "check"])
    verify_files("after", ROOT)
    (BACKUP / "installed.json").write_text(json.dumps({
        "marker": next_marker, "files_verified": len(manifest["files"]),
        "data_fingerprint": "PASS", "database_container_unchanged": True,
    }, indent=2))
    checksums = {name: digest(BACKUP / name) for name in (
        "source-before.tar.gz", "database-before.dump", "data-before.json", "install-manifest.json",
    )}
    (BACKUP / "backup-checksums.json").write_text(json.dumps(checksums, indent=2))
    print(json.dumps({"source_sha": manifest["source_sha"], "files_verified": len(manifest["files"]),
                      "data_fingerprint": "PASS", "web_started": True}))
except Exception:
    if stopped and not opened:
        run(["docker", "compose", "stop", "web"])
        if snapshotted:
            for name, hashes in manifest["files"].items():
                if hashes["before"] is None:
                    (ROOT / name).unlink(missing_ok=True)
            with tarfile.open(BACKUP / "source-before.tar.gz") as archive:
                archive.extractall(ROOT, filter="data")
            verify_files("before", ROOT)
        run(["docker", "compose", "up", "-d", "--no-deps", "--no-build", "web"])
        print("Previous school source restored; database dump NOT restored")
    raise
