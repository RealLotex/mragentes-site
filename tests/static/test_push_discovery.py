import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


def source(path):
    return (ROOT / path).read_text(encoding="utf-8")


@pytest.mark.trace("PUSH-DISCOVERY-001")
@pytest.mark.red_expected
def test_notes_offer_push_in_context_with_one_real_control() -> None:
    article = source("layouts/notas/single.html")
    index = source("layouts/notas/list.html")
    footer = source("layouts/partials/colophon.html")
    control = source("layouts/partials/push-control.html")
    invitation = source("layouts/partials/push-invitation.html")
    marker = '{{ partial "push-invitation.html" . }}'

    assert article.index('data-note-text') < article.index(marker) < article.index('class="note-end"')
    assert index.index(marker) < index.index('data-filter>')
    assert 'id="avisos"' in invitation
    assert '{{ partial "push-control.html" . }}' in invitation
    assert '/notas/index.xml' in control
    assert 'eq .Section "notas"' in footer
    assert 'href="#avisos"' in footer
    assert '{{ else }}' in footer
    assert '{{ partial "push-control.html" . }}' in footer
    assert sum(template.count('data-push-btn') for template in (article, index, footer, invitation)) == 0
    assert control.count('data-push-btn') == control.count('data-push-status') == 1
    assert 'hidden aria-pressed="false"' in control


@pytest.mark.trace("PUSH-DISCOVERY-003")
@pytest.mark.red_expected
def test_push_control_hidden_state_wins_over_button_display() -> None:
    styles = source("assets/css/main.css")
    assert re.search(r"\[data-push-btn\]\[hidden\]\s*\{\s*display:\s*none;\s*\}", styles)
