from __future__ import annotations

import re
import shutil
import struct
import subprocess
import zlib
from pathlib import Path

import pytest

from tests.support.contracts import ROOT


def _build(tmp_path: Path, notes: list[tuple[str, str, str]], body: str = "Texto de la nota.") -> str:
    """Render the real home with isolated content, including weighted/draft notes."""
    hugo = shutil.which("hugo")
    assert hugo, "Hugo is required to verify the home build"
    (tmp_path / "layouts/partials").mkdir(parents=True)
    (tmp_path / "content/notas").mkdir(parents=True)
    shutil.copyfile(ROOT / "hugo.toml", tmp_path / "hugo.toml")
    shutil.copyfile(ROOT / "layouts/index.html", tmp_path / "layouts/index.html")
    shutil.copyfile(ROOT / "layouts/index.newssitemap.xml", tmp_path / "layouts/index.newssitemap.xml")
    shutil.copyfile(ROOT / "layouts/partials/colophon.html", tmp_path / "layouts/partials/colophon.html")
    shutil.copyfile(ROOT / "layouts/partials/masthead.html", tmp_path / "layouts/partials/masthead.html")
    shutil.copyfile(ROOT / "layouts/partials/schema.html", tmp_path / "layouts/partials/schema.html")
    if (ROOT / "assets/authors").exists():
        shutil.copytree(ROOT / "assets/authors", tmp_path / "assets/authors")
    (tmp_path / "layouts/notas").mkdir()
    shutil.copyfile(ROOT / "layouts/notas/single.html", tmp_path / "layouts/notas/single.html")
    shutil.copyfile(ROOT / "layouts/notas/list.html", tmp_path / "layouts/notas/list.html")
    for name in ("push-control.html", "push-invitation.html"):
        shutil.copyfile(ROOT / "layouts/partials" / name, tmp_path / "layouts/partials" / name)
    for partial in (ROOT / "layouts/partials").glob("note-*.html"):
        shutil.copyfile(partial, tmp_path / "layouts/partials" / partial.name)
    for partial in (ROOT / "layouts/partials").glob("home-*.html"):
        shutil.copyfile(partial, tmp_path / "layouts/partials" / partial.name)
    (tmp_path / "layouts/_default").mkdir()
    shutil.copyfile(ROOT / "layouts/_default/single.html", tmp_path / "layouts/_default/single.html")
    shutil.copyfile(ROOT / "content/nosotros.md", tmp_path / "content/nosotros.md")
    (tmp_path / "layouts/_default/baseof.html").write_text(
        '{{ partial "schema.html" . }}{{ partial "masthead.html" . }}<main>{{ block "main" . }}{{ end }}</main>{{ partial "colophon.html" . }}', encoding="utf-8"
    )
    (tmp_path / "layouts/partials/closer.html").write_text(
        '<a href="/contacto/">Contame tu caso</a>', encoding="utf-8"
    )
    image_path = tmp_path / "static/images/stock/fixture.png"
    image_path.parent.mkdir(parents=True)

    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    image_path.write_bytes(
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", 1200, 675, 8, 2, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress((b"\0" + b"\xa8\x39\x1b" * 1200) * 675))
        + chunk(b"IEND", b"")
    )
    for slug, date, extra in notes:
        (tmp_path / f"content/notas/{slug}.md").write_text(
            f'---\ntitle: "{slug}"\ndate: "{date}"\nslug: "{slug}"\n'
            f'description: "Resumen de {slug}"\n{extra}\n---\n{body}\n',
            encoding="utf-8",
        )
    (tmp_path / "content/servicios.md").write_text(
        '---\ntitle: "Servicios"\ndate: "2021-01-01"\n---\nServicios.', encoding="utf-8"
    )
    result = subprocess.run(
        [hugo, "--quiet", "--destination", str(tmp_path / "public")],
        cwd=tmp_path, capture_output=True, text=True, encoding="utf-8",
    )
    assert result.returncode == 0, result.stderr
    return (tmp_path / "public/index.html").read_text(encoding="utf-8")


@pytest.mark.trace("HOME-NOTES-001")
@pytest.mark.red_expected
@pytest.mark.visual
def test_home_puts_latest_published_notes_between_offer_and_services(tmp_path: Path) -> None:
    image = 'image: "/images/stock/fixture.png"\nimage_alt: "Ilustración de prueba"'
    home = _build(tmp_path, [
        ("old-weighted", "2020-01-01", "weight: 1"),
        ("third", "2020-01-02", image),
        ("second", "2020-01-03", image),
        ("latest", "2020-01-04", image),
        ("draft", "2020-01-05", "draft: true"),
        ("future", "2099-01-01", ""),
    ])
    assert home.index("Contactanos</a>") < home.index('id="t-notas"') < home.index('id="t-catalogo"')
    note_links = re.findall(r'href="(/notas/[^\"]+/)"', home)
    assert note_links == ["/notas/latest/", "/notas/second/", "/notas/third/"]
    assert "creationofadam.png" not in home
    assert home.count("<h1>") == 1
    assert home.count('<article class="latest-note') == 3
    assert 'href="/notas/"' in home


@pytest.mark.trace("HOME-NOTES-002")
@pytest.mark.red_expected
@pytest.mark.visual
def test_home_uses_assigned_image_with_responsive_local_derivatives(tmp_path: Path) -> None:
    home = _build(tmp_path, [("latest", "2020-01-01",
        'image: "/images/stock/fixture.png"\nimage_alt: "Ilustración de prueba"')])
    assert 'alt="Ilustración de prueba"' in home
    assert "srcset=" in home and "sizes=" in home
    assert 'width="960" height="540"' in home
    sources = re.findall(r'(/note-images/[^\s\"]+\.webp)', home)
    assert sources, "Home must serve optimized versions of the assigned illustration"
    for source in sources:
        output = tmp_path / "public" / source.lstrip("/")
        assert output.is_file()
        assert output.stat().st_size < 100_000


@pytest.mark.trace("HOME-NOTES-003")
@pytest.mark.red_expected
@pytest.mark.visual
@pytest.mark.parametrize("count", [0, 1, 2])
def test_home_handles_fewer_notes_and_missing_images(tmp_path: Path, count: int) -> None:
    home = _build(tmp_path, [(f"note-{i}", f"2020-01-0{i + 1}", "") for i in range(count)])
    assert home.count('<article class="latest-note') == count
    assert ('id="t-notas"' in home) == (count > 0)
    assert '<img src=""' not in home
    assert 'id="t-catalogo"' in home and 'href="/contacto/"' in home


@pytest.mark.trace("HOME-NOTES-004")
@pytest.mark.red_expected
@pytest.mark.parametrize("workflow", ["ci.yml", "deploy.yml"])
def test_ci_installs_the_production_hugo_before_rendering_contracts(workflow: str) -> None:
    source = (ROOT / ".github/workflows" / workflow).read_text(encoding="utf-8")
    python_job = source.split("      - name: Run Python contracts", 1)[0]
    assert "peaceiris/actions-hugo@6e295a6a0c9087bf374299e9d67f9d2edab9f18f" in python_job
    assert 'hugo-version: "0.128.0"' in python_job
    assert "extended: true" in python_job


@pytest.mark.trace("HOME-NOTES-005")
@pytest.mark.red_expected
@pytest.mark.visual
def test_brand_illustration_moves_to_about_with_its_caption(tmp_path: Path) -> None:
    home = _build(tmp_path, [])
    about = (tmp_path / "public/nosotros/index.html").read_text(encoding="utf-8")
    assert "creationofadam.png" not in home
    assert 'src="/creationofadam.png"' in about
    assert "La creación de Adán" in about and "Dominio público" in about
    assert "de ahí sale la mano" in about
    assert 'loading="lazy"' in about


@pytest.mark.trace("HOME-NOTES-006")
@pytest.mark.red_expected
@pytest.mark.visual
def test_home_keeps_the_short_offer_and_moves_location_to_visible_footer(tmp_path: Path) -> None:
    home = _build(tmp_path, [])
    offer = home.split('<section class="cover', 1)[1].split("</section>", 1)[0]
    footer = home.split("<footer", 1)[1]
    assert "Contactanos para conocer qué herramientas de inteligencia artificial podés aplicar a tu negocio" in offer
    assert "Automatización · Gálvez" not in offer
    assert "Marcos Rosich trabaja desde Gálvez" not in offer
    assert "Facturas que se emiten" not in offer
    assert "Contactanos</a>" in offer
    assert "Automatización · Gálvez · Santa Fe" in footer


@pytest.mark.trace("HOME-NOTES-007")
@pytest.mark.red_expected
@pytest.mark.visual
def test_public_pages_share_search_and_contact_controls_in_the_header(tmp_path: Path) -> None:
    home = _build(tmp_path, [])
    header = home.split('<header class="masthead">', 1)[1].split("</header>", 1)[0]
    assert "masthead-cta" not in header
    assert home.count("Contactanos</a>") == 1
    assert "Contar mi caso" not in home and "Escribinos" not in home
    about = (tmp_path / "public/nosotros/index.html").read_text(encoding="utf-8")
    about_header = about.split('<header class="masthead">', 1)[1].split("</header>", 1)[0]
    assert "masthead-cta" not in about_header
    assert "Contactanos</a>" not in about_header
    assert 'href="/contacto/">Contacto</a>' in header
    assert 'href="/contacto/">Contacto</a>' in about_header
    assert "Escribinos" not in about_header
    for masthead in (header, about_header):
        assert 'href="/notas/#q"' in masthead and 'aria-label="Buscar notas"' in masthead
        assert 'href="/contacto/">Hablemos' in masthead


@pytest.mark.trace("HOME-NOTES-008")
@pytest.mark.red_expected
@pytest.mark.visual
def test_site_uses_brand_orange_and_reserves_green_for_note_promotion() -> None:
    css = (ROOT / "assets/css/main.css").read_text(encoding="utf-8")
    assert "--minio: #a8391b;" in css
    banner = re.search(r"\.home-intro\s*\{([^}]+)", css).group(1)
    assert "background: var(--accent-soft);" in banner
    assert "border:" in banner and "border-left:" in banner
    assert re.search(r"\.closer \.band-head hgroup p\s*\{\s*color:\s*var\(--bone\);", css)

    def green_colors(rules: str) -> set[str]:
        greens = set()
        for color in re.findall(r"#([0-9a-f]{6})(?:[0-9a-f]{2})?\b", rules, re.I):
            red, green, blue = (int(color[i:i + 2], 16) for i in (0, 2, 4))
            if green - red >= 6 and blue - green <= 2:
                greens.add(color)
        return greens

    promo_blocks = r"(?m)^\.note-promo[^{]*\{[^}]*\}"
    assert green_colors("".join(re.findall(promo_blocks, css))), "The note CTA must keep its green"
    outside_promo = green_colors(re.sub(promo_blocks, "", css))
    assert not outside_promo, f"Green styles outside the note CTA: {sorted(outside_promo)}"


@pytest.mark.trace("PUSH-DISCOVERY-002")
@pytest.mark.red_expected
@pytest.mark.visual
def test_hugo_renders_one_push_control_with_discovery_links(tmp_path: Path) -> None:
    home = _build(tmp_path, [("latest", "2020-01-02", "")], body="Texto de la nota.")
    index = (tmp_path / "public/notas/index.html").read_text(encoding="utf-8")
    note = (tmp_path / "public/notas/latest/index.html").read_text(encoding="utf-8")
    assert home.count("data-push-btn") == 1
    assert 'id="avisos"' not in home
    for page in (index, note):
        assert page.count('id="avisos"') == page.count("data-push-btn") == 1
        assert 'href="#avisos"' in page and 'href="/notas/index.xml"' in page
    assert index.index('id="avisos"') < index.index('id="q"')
    assert note.index("Texto de la nota.") < note.index('id="avisos"')
