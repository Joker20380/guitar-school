"""Isolated Chromium check: temporary DB/files, synthetic lesson, no real students."""
import argparse
import io
import json
import os
from pathlib import Path
import sys
import tempfile
import threading
import wave
from concurrent.futures import ThreadPoolExecutor
from socketserver import ThreadingMixIn
from wsgiref.simple_server import WSGIRequestHandler, WSGIServer, make_server

from PIL import Image, ImageDraw
from playwright.sync_api import expect, sync_playwright


class PreviewServer(ThreadingMixIn, WSGIServer):
    daemon_threads = True


class QuietHandler(WSGIRequestHandler):
    def log_message(self, *arguments):
        pass


parser = argparse.ArgumentParser()
parser.add_argument("--output", type=Path, default=Path(".preview/material-previews"))
options = parser.parse_args()
options.output.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
os.environ["DJANGO_SETTINGS_MODULE"] = "config.test_settings"

with tempfile.TemporaryDirectory(prefix="phoenix-material-check-") as temporary:
    import django
    from django.conf import settings

    settings.DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": str(Path(temporary) / "test.sqlite3")}}
    settings.PRIVATE_MEDIA_ROOT = Path(temporary) / "private"
    settings.MEDIA_ROOT = Path(temporary) / "public"
    settings.ALLOWED_HOSTS = ["127.0.0.1", "testserver"]
    settings.DEBUG = True
    django.setup()

    from django.contrib.auth import get_user_model
    from django.contrib.staticfiles.handlers import StaticFilesHandler
    from django.core.files.uploadedfile import SimpleUploadedFile
    from django.core.management import call_command
    from django.core.wsgi import get_wsgi_application
    from django.test import Client
    from django.urls import reverse
    from courses.models import Course, CourseEnrollment, CourseMaterial, Lesson, LessonMaterial

    call_command("migrate", verbosity=0)
    student = get_user_model().objects.create_user(username="preview-student")
    course = Course.objects.create(title="Material preview check", slug="material-preview-check", short_description="Synthetic course", description="Isolated browser fixture")
    lesson = Lesson.objects.create(course=course, title="Lesson 1 — practice materials")
    enrollment = CourseEnrollment.objects.create(course=course, user=student, student_name="Synthetic student")
    image = Image.new("RGB", (600, 800), "white")
    drawing = ImageDraw.Draw(image)
    drawing.text((50, 60), "PHOENIX SONG / PREVIEW TEST", fill="black", font_size=26)
    drawing.text((50, 150), "C     G     Am     F", fill="black", font_size=42)
    drawing.text((50, 250), "Synthetic lesson notes", fill="black", font_size=28)
    pdf_bytes = io.BytesIO()
    image.save(pdf_bytes, "PDF")
    pdf = LessonMaterial.objects.create(lesson=lesson, title="Practice notes — PDF", file=SimpleUploadedFile("practice.pdf", pdf_bytes.getvalue()))
    CourseMaterial.objects.create(course=course, title="Course handbook", file=SimpleUploadedFile("handbook.pdf", pdf_bytes.getvalue()))
    image_bytes = io.BytesIO()
    image.save(image_bytes, "PNG")
    LessonMaterial.objects.create(lesson=lesson, title="Chord sheet", file=SimpleUploadedFile("chords.png", image_bytes.getvalue()))
    audio_bytes = io.BytesIO()
    with wave.open(audio_bytes, "wb") as audio_file:
        audio_file.setnchannels(1)
        audio_file.setsampwidth(2)
        audio_file.setframerate(8000)
        audio_file.writeframes(b"\x00\x00" * 8000)
    LessonMaterial.objects.create(lesson=lesson, title="Practice backing audio", file=SimpleUploadedFile("practice.wav", audio_bytes.getvalue()))
    LessonMaterial.objects.create(lesson=lesson, title="Practice instructions", file=SimpleUploadedFile("instructions.txt", b"Play each chord four times.\n<script>parent.previewUnsafe = true</script>"))
    LessonMaterial.objects.create(lesson=lesson, title="Guitar Pro tabs", file=SimpleUploadedFile("practice.gp5", b"Synthetic download fixture"))
    LessonMaterial.objects.create(lesson=lesson, title="External resource", external_url="https://example.com/resource")
    client = Client()
    client.force_login(student)
    server = make_server("127.0.0.1", 0, StaticFilesHandler(get_wsgi_application()), server_class=PreviewServer, handler_class=QuietHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base_url = f"http://127.0.0.1:{server.server_port}"
    results = []
    try:
        with sync_playwright() as playwright:
            executable = os.environ.get("CHROMIUM_EXECUTABLE_PATH")
            browser = playwright.chromium.launch(executable_path=executable, channel=None if executable else "chromium")
            recorder = browser.new_page()
            video_bytes = recorder.evaluate("""async () => {
                const canvas = document.createElement('canvas');
                canvas.width = 320; canvas.height = 180;
                const painter = canvas.getContext('2d');
                painter.fillStyle = '#cda45e'; painter.fillRect(0, 0, 320, 180);
                const stream = canvas.captureStream(10);
                const recorder = new MediaRecorder(stream, {mimeType: 'video/webm;codecs=vp8'});
                const chunks = [];
                recorder.ondataavailable = event => chunks.push(event.data);
                const stopped = new Promise(resolve => recorder.onstop = resolve);
                recorder.start();
                const animation = setInterval(() => {
                    painter.fillStyle = '#111';
                    painter.fillRect(Date.now() % 300, 20, 8, 140);
                }, 50);
                await new Promise(resolve => setTimeout(resolve, 500));
                clearInterval(animation);
                recorder.stop(); await stopped;
                stream.getTracks().forEach(track => track.stop());
                return Array.from(new Uint8Array(await new Blob(chunks).arrayBuffer()));
            }""")
            recorder.close()
            with ThreadPoolExecutor(max_workers=1) as executor:
                executor.submit(LessonMaterial.objects.create, lesson_id=lesson.pk, title="Practice video", file=SimpleUploadedFile("practice.webm", bytes(video_bytes))).result()
            for width in (320, 390, 768, 1440):
                for language in ("en", "ru"):
                    context = browser.new_context(viewport={"width": width, "height": 1000})
                    context.add_cookies([
                        {"name": settings.SESSION_COOKIE_NAME, "value": client.cookies[settings.SESSION_COOKIE_NAME].value, "url": base_url},
                        {"name": "phoenix_songs_language", "value": language, "url": base_url},
                    ])
                    page = context.new_page()
                    errors = []
                    downloads = []
                    page.on("pageerror", lambda error: errors.append(str(error)))
                    page.on("download", lambda download: downloads.append(download))
                    response = page.goto(base_url + reverse("courses:student_course", args=[course.slug]), wait_until="domcontentloaded")
                    assert response.status == 200
                    page.evaluate("document.fonts.ready")
                    expect(page.locator(".material-card")).to_have_count(8)
                    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth + 1"), (width, language, "overflow")
                    for card in page.locator(".material-card").all():
                        card.scroll_into_view_if_needed()
                    expect(page.locator(".material-preview-image img")).to_be_visible()
                    assert page.locator(".material-preview-image img").evaluate("image => image.complete && image.naturalWidth > 0")
                    for selector in (".material-preview-audio", ".material-preview-video"):
                        player = page.locator(selector)
                        player.evaluate("player => player.load()")
                        page.wait_for_function("selector => document.querySelector(selector).readyState >= 2", arg=selector)
                        player.evaluate("player => { player.loop = true; return player.play(); }")
                        assert not player.evaluate("player => player.paused"), selector
                        player.evaluate("player => player.pause()")
                    text_frame = page.frame_locator(".material-preview-text")
                    expect(text_frame.locator("body")).to_contain_text("<script>parent.previewUnsafe = true</script>")
                    assert not page.evaluate("Boolean(window.previewUnsafe)")
                    pdf_card = page.locator(".material-card").filter(has=page.get_by_text("Practice notes — PDF", exact=True))
                    pdf_card.scroll_into_view_if_needed()
                    pdf_frame = pdf_card.frame_locator("iframe")
                    expect(pdf_frame.locator("body")).to_be_visible()
                    assert pdf_card.locator("iframe").element_handle().content_frame().evaluate("document.contentType") == "application/pdf"
                    assert not downloads, "Inline preview unexpectedly downloaded a file"
                    with page.expect_popup() as popup_info:
                        pdf_card.locator(".material-actions a[target='_blank']").click()
                    popup = popup_info.value
                    popup.wait_for_load_state("domcontentloaded")
                    assert popup.url.endswith(pdf.file.url)
                    assert popup.evaluate("window.opener === null")
                    assert popup.evaluate("document.contentType") == "application/pdf"
                    popup.close()
                    with page.expect_download() as download_info:
                        pdf_card.locator("a[href$='?download=1']").click()
                    download = download_info.value
                    assert download.suggested_filename == "practice.pdf"
                    with tempfile.TemporaryDirectory(prefix="phoenix-pdf-download-") as download_dir:
                        downloaded = Path(download_dir) / "practice.pdf"
                        download.save_as(downloaded)
                        assert downloaded.read_bytes() == pdf_bytes.getvalue()
                    assert not errors, errors
                    if width in (390, 1440):
                        pdf_card.screenshot(path=str(options.output / f"pdf-{language}-{width}.png"))
                        page.locator(".lesson-materials").screenshot(path=str(options.output / f"materials-{language}-{width}.png"))
                    results.append({"language": language, "width": width, "cards": 8, "pdf_tab_download": "PASS", "audio_video": "PASS", "overflow": False})
                    context.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join()
    (options.output / "results.json").write_text(json.dumps(results, indent=2))
    print(json.dumps(results, indent=2))
