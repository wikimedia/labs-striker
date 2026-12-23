import re

from django import template
from django.conf import settings
from django.utils.html import format_html

register = template.Library()
full_commit_id = re.compile(r"[0-9a-f]{40}")


@register.simple_tag()
def deployed_commit():
    commit = settings.GIT_HEAD
    if not full_commit_id.fullmatch(commit):
        return ""
    return format_html(
        'Running <a href="https://gerrit.wikimedia.org/r/plugins/gitiles/labs/striker/+/{}" class="striker-link">{}</a>.',
        commit,
        commit[:8],
    )
