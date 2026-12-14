"""Phone layout: every figure a page shows has a portrait twin, pages offer it, the twin is drawn for a narrow
screen, and every figure has its folded text description. Standard library only; needs no data/ folder.

Run from the repository root:  python3 -m unittest discover -s tests -v
"""
import glob
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import mobile_pictures  # noqa: E402
import build_readme_excerpts  # noqa: E402

ASSETS = os.path.join(ROOT, "guide", "assets")
FOLDERS = ("banner", "diagrams")


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def shown_figures():
    out = set()
    for page in mobile_pictures.pages():
        out.update(os.path.basename(x) for x in re.findall(r'(?:!\[[^\]]*\]\(|src=")([\w./-]+\.svg)', read(page)))
    return out


class MobileTest(unittest.TestCase):
    def test_every_shown_figure_has_a_phone_twin(self):
        shown = shown_figures()
        self.assertTrue(shown)
        for folder in FOLDERS:
            for svg in sorted(glob.glob(os.path.join(ASSETS, folder, "*.svg"))):
                name = os.path.basename(svg)
                if "-mobile" in name:
                    self.assertTrue(os.path.exists(svg.replace("-mobile", "")), "phone twin without desktop figure: " + name)
                elif name in shown:
                    self.assertTrue(os.path.exists(os.path.join(os.path.dirname(svg), mobile_pictures.twin(name))),
                                    "no phone twin for " + name)

    def test_phone_twins_are_480_wide_static_with_readable_text(self):
        twins = sorted(glob.glob(os.path.join(ASSETS, "*", "*-mobile.*.svg")))
        self.assertTrue(twins)
        for svg in twins:
            raw = read(svg)
            m = re.search(r'viewBox="\s*[-0-9.]+[ ,]+[-0-9.]+[ ,]+([0-9.]+)', raw)
            self.assertTrue(m, "no viewBox: " + svg)
            self.assertLessEqual(float(m.group(1)), 480.5, os.path.basename(svg))
            sizes = [float(x) for x in re.findall(r"font-size\s*[=:]\s*[\"']?([0-9.]+)", raw)]
            # 15 units at 480 wide is 12.2 px when a phone shows the figure 390 px wide
            self.assertGreaterEqual(min(sizes), 15, os.path.basename(svg) + " has text below 15 units")
            self.assertNotIn("<animate", raw, os.path.basename(svg) + " is animated")
            for need in ("<title", "<desc", 'role="img"'):
                self.assertIn(need, raw, os.path.basename(svg) + " lacks " + need)

    def test_twin_has_the_title_and_description_of_its_desktop_figure(self):
        for svg in sorted(glob.glob(os.path.join(ASSETS, "*", "*-mobile.*.svg"))):
            desk = svg.replace("-mobile", "")
            for tag in ("title", "desc"):
                a = re.search(r"<%s\b[^>]*>(.*?)</%s>" % (tag, tag), read(svg), re.S).group(1)
                b = re.search(r"<%s\b[^>]*>(.*?)</%s>" % (tag, tag), read(desk), re.S).group(1)
                self.assertEqual(a, b, "%s differs: %s" % (tag, os.path.basename(svg)))

    def test_pages_offer_the_phone_twin_and_sources_exist(self):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools/mobile_pictures.py"), "--check"],
                           capture_output=True, text=True, cwd=ROOT)
        self.assertEqual(r.returncode, 0, r.stdout[-3000:])

    def test_twin_names(self):
        self.assertEqual(mobile_pictures.twin("a/b/x.en.svg"), "a/b/x-mobile.en.svg")
        self.assertEqual(mobile_pictures.twin("x.svg"), "x-mobile.svg")

    def test_markup_is_idempotent_and_keeps_alt(self):
        page = os.path.join(ROOT, "guide", "RESULTS.md")
        line = '![a "b" & c](assets/diagrams/density-results.en.svg)'
        once = mobile_pictures.to_picture(line, page)
        self.assertIn('srcset="assets/diagrams/density-results-mobile.en.svg"', once)
        self.assertIn('alt="a &quot;b&quot; &amp; c"', once)
        self.assertEqual(mobile_pictures.to_picture(once, page), once)
        self.assertEqual(mobile_pictures.to_picture("![x](assets/diagrams/none.en.svg)", page), "![x](assets/diagrams/none.en.svg)")

    def test_icons_without_twin_are_not_touched(self):
        icon = '| <img src="guide/assets/icons/study.svg" width="44" alt="study icon"> | **x** |'
        self.assertEqual(mobile_pictures.to_picture(icon, os.path.join(ROOT, "README.md")), icon)

    def test_figure_descriptions_equal_the_svg_desc(self):
        """Each folded 'Figure description' block is the desktop SVG's <desc>, verbatim, in the figure's language, and
        each figure whose <desc> is longer than its alt has one (under its caption line, when it has one)."""
        blocks = 0
        for page in mobile_pictures.pages():
            text = read(page)
            for m in mobile_pictures.FIG_UNIT.finditer(text):
                src, alt = mobile_pictures.figure_of(m.group(0))
                desc = mobile_pictures.svg_desc(os.path.join(os.path.dirname(page), src))
                tail = text[m.end():]
                d = re.match(r"\n\n<details><summary>(Figure description|Описание рисунка)</summary>\n\n(.*?)\n\n</details>", tail, re.S)
                if desc and len(desc) > len(alt):
                    self.assertTrue(d, "no description under %s in %s" % (src, page))
                    self.assertEqual(mobile_pictures.unescape_text(d.group(2)), desc, "%s in %s" % (src, page))
                    self.assertEqual(d.group(1), "Описание рисунка" if src.endswith(".ru.svg") else "Figure description")
                    blocks += 1
                else:
                    self.assertFalse(d, "description under %s although the desc is no longer than the alt" % src)
        self.assertGreater(blocks, 0)

    def test_descriptions_are_idempotent_and_replace_stale_text(self):
        page = os.path.join(ROOT, "guide", "RESULTS.md")
        line = ('<picture><source media="(max-width: 600px)" srcset="assets/diagrams/density-results-mobile.en.svg">'
                '<img src="assets/diagrams/density-results.en.svg" alt="x"></picture>')
        once = mobile_pictures.add_descriptions(line + "\n\nnext", page)
        self.assertIn("<summary>Figure description</summary>", once)
        self.assertEqual(mobile_pictures.add_descriptions(once, page), once)
        stale = once.replace("<summary>Figure description</summary>\n\n", "<summary>Figure description</summary>\n\nOLD ")
        self.assertEqual(mobile_pictures.add_descriptions(stale, page), once)
        captioned = mobile_pictures.add_descriptions(line + "<br>\n<sub>caption</sub>\n\nnext", page)
        self.assertIn("<sub>caption</sub>\n\n<details>", captioned)

    def test_readme_excerpts_move_the_phone_twin_with_the_figure(self):
        line = '<picture><source media="(max-width: 600px)" srcset="assets/diagrams/x-mobile.en.svg"><img src="assets/diagrams/x.en.svg"></picture>'
        out = build_readme_excerpts.rebase(line, "STUDY.md")
        self.assertIn('srcset="guide/assets/diagrams/x-mobile.en.svg"', out)
        self.assertIn('src="guide/assets/diagrams/x.en.svg"', out)


if __name__ == "__main__":
    unittest.main()
