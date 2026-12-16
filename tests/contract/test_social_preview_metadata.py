"""Verify social previews through Hugo's real base template."""

from html.parser import HTMLParser
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
import unittest

import pytest


ROOT = Path(__file__).resolve().parents[2]
PREVIEW = "/images/social-preview.png"
BASE_URL = "https://mragentes.com.ar"


class _MetaParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.values = {}

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        key = attributes.get("property") or attributes.get("name")
        if tag == "meta" and key:
            self.values[key] = attributes.get("content")


class SocialPreviewMetadataTest(unittest.TestCase):
    @pytest.fixture(autouse=True)
    def _use_test_directory(self, tmp_path):
        self.temp_root = tmp_path

    @pytest.mark.trace("SOCIAL-PREVIEW-001")
    @pytest.mark.red_expected
    def test_hugo_uses_brand_preview_and_preserves_article_images(self):
        with tempfile.TemporaryDirectory(dir=self.temp_root) as directory:
            site = Path(directory)
            for folder in ("layouts/_default", "layouts/notas", "layouts/partials", "assets/js", "content/notas"):
                (site / folder).mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / "layouts/_default/baseof.html", site / "layouts/_default/baseof.html")
            services = (ROOT / "content/servicios.md").read_text(encoding="utf-8")
            frontmatter = services.split("---", 2)[1]
            (site / "content/servicios.md").write_text(f"---{frontmatter}---\nServicios.\n", encoding="utf-8")
            (site / "hugo.toml").write_text('baseURL = "https://mragentes.com.ar/"\ntitle = "MR Agentes"\n', encoding="utf-8")
            for name in ("masthead", "colophon", "push-prompt", "schema"):
                (site / f"layouts/partials/{name}.html").write_text("", encoding="utf-8")
            (site / "layouts/partials/note-author.html").write_text('{{ return (dict "name" "MR Agentes") }}', encoding="utf-8")
            for name in ("site", "push", "push-prompt"):
                (site / f"assets/js/{name}.js").write_text("void 0;", encoding="utf-8")
            for name in ("layouts/index.html", "layouts/_default/single.html", "layouts/notas/single.html"):
                (site / name).write_text('{{ define "main" }}{{ .Content }}{{ end }}', encoding="utf-8")
            (site / "content/_index.md").write_text('---\ntitle: "Inicio"\n---\n', encoding="utf-8")
            (site / "content/notas/ejemplo.md").write_text(
                '---\ntitle: "Ejemplo"\nimage: "/images/stock/propia.jpg"\nimage_alt: "Imagen propia"\n---\n', encoding="utf-8"
            )
            result = subprocess.run(["hugo"], cwd=site, capture_output=True, text=True, encoding="utf-8")
            self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
            for page in ("index.html", "servicios/index.html"):
                meta = _MetaParser()
                meta.feed((site / "public" / page).read_text(encoding="utf-8"))
                self.assertEqual(meta.values["og:image"], BASE_URL + PREVIEW)
                self.assertEqual(meta.values["twitter:image"], BASE_URL + PREVIEW)
                self.assertEqual(meta.values["og:image:alt"], "MR Agentes: automatización, datos e inteligencia artificial")
            meta = _MetaParser()
            meta.feed((site / "public/notas/ejemplo/index.html").read_text(encoding="utf-8"))
            self.assertEqual(meta.values["og:image"], BASE_URL + "/images/stock/propia.jpg")
            self.assertEqual(meta.values["twitter:image"], BASE_URL + "/images/stock/propia.jpg")
            self.assertEqual(meta.values["og:image:alt"], "Imagen propia")

    @pytest.mark.trace("SOCIAL-PREVIEW-002")
    @pytest.mark.red_expected
    def test_preview_is_a_landscape_png_for_social_sharing(self):
        data = (ROOT / "static" / PREVIEW.lstrip("/")).read_bytes()
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual(struct.unpack(">II", data[16:24]), (1200, 630))


if __name__ == "__main__":
    unittest.main()
