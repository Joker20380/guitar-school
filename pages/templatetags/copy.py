from django import template
from django.utils.html import format_html
from config.i18n import text

register = template.Library()


@register.simple_tag
def b(english, russian):
    return text(english, russian)


@register.filter
def emphasize_school(value):
    before, school, after = value.partition("Phoenix Song")
    if not school:
        return value
    return format_html("{}<strong>{}</strong>{}", before, school, after)
