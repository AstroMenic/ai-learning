#!/usr/bin/env python3
"""Exercise the site checker against disposable, realistic site fixtures."""
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name('validate_site.py')


class SiteValidationTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.root = Path(self.directory.name)
        self.index('<h1>Guide collection</h1>')

    def tearDown(self):
        self.directory.cleanup()

    def index(self, body):
        self.write('index.html', self.page(body))

    def page(self, body):
        return '<!doctype html><html lang="en"><head><title>AI guide</title></head><body>' + body + '</body></html>'

    def write(self, path, text):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding='utf-8')

    def check(self, *pages):
        return subprocess.run([sys.executable, str(SCRIPT), '--root', str(self.root), *pages], capture_output=True, text=True)

    def test_accepts_valid_navigation_images_and_encoded_paths(self):
        self.index('<a href="notes/guide.html#context">Read</a><a href="https://example.com/no-network-needed">Source</a>')
        self.write('notes/guide.html', self.page('<h1 id="context">Context</h1><a href="../index.html">Home</a><picture><source srcset="../assets/diagram.svg 1x, ../assets/diagram%20mobile.svg 2x"><img src="../assets/diagram.svg" alt="Context inputs"></picture><div aria-labelledby="context">Explanation</div>'))
        for name in ['diagram.svg', 'diagram mobile.svg']:
            self.write('assets/' + name, '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10"><title>Diagram</title></svg>')
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_rejects_a_missing_cross_page_anchor(self):
        self.index('<a href="notes/guide.html#missing">Read</a>')
        self.write('notes/guide.html', self.page('<h1 id="present">Guide</h1>'))
        self.assertNotEqual(self.check().returncode, 0)

    def test_rejects_duplicate_ids(self):
        self.index('<h1 id="same">Guide</h1><p id="same">Another</p>')
        self.assertNotEqual(self.check().returncode, 0)

    def test_rejects_missing_assets(self):
        self.index('<img src="assets/missing.svg" alt="A diagram">')
        self.assertNotEqual(self.check().returncode, 0)

    def test_rejects_malformed_svg(self):
        self.write('assets/diagram.svg', '<svg><rect></svg>')
        self.assertNotEqual(self.check().returncode, 0)

    def test_rejects_paths_outside_the_site(self):
        self.index('<a href="../outside.html">Outside</a>')
        self.assertNotEqual(self.check().returncode, 0)

    def test_accepts_the_pages_project_prefix(self):
        self.index('<a href="/ai-learning/notes/guide.html#topic">Read</a>')
        self.write('notes/guide.html', self.page('<h1 id="topic">Guide</h1>'))
        result = self.check()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_rejects_an_absolute_path_that_loses_the_project_prefix(self):
        self.index('<a href="/notes/guide.html">Read</a>')
        self.write('notes/guide.html', self.page('<h1>Guide</h1>'))
        self.assertNotEqual(self.check().returncode, 0)

    def test_requires_metadata_and_image_alt_attributes(self):
        self.write('index.html', '<html><body><img src="diagram.svg"></body></html>')
        self.write('diagram.svg', '<svg xmlns="http://www.w3.org/2000/svg"/>')
        self.assertNotEqual(self.check().returncode, 0)

    def test_rejects_unresolved_aria_label_references(self):
        self.index('<section aria-labelledby="absent"><h1>Guide</h1></section>')
        self.assertNotEqual(self.check().returncode, 0)

    def test_accepts_a_decorative_image_with_empty_alt(self):
        self.index('<img src="decoration.svg" alt="">')
        self.write('decoration.svg', '<svg xmlns="http://www.w3.org/2000/svg"/>')
        self.assertEqual(self.check().returncode, 0)

    def test_targeted_page_checks_still_resolve_other_page_anchors(self):
        self.index('<a href="notes/guide.html#topic">Read</a>')
        self.write('notes/guide.html', self.page('<h1 id="topic">Guide</h1>'))
        self.assertEqual(self.check('index.html').returncode, 0)

    def test_rejects_symlinked_html_outside_the_site_root(self):
        with tempfile.TemporaryDirectory() as external:
            outside = Path(external) / 'outside.html'
            outside.write_text(self.page('<h1>Outside</h1>'), encoding='utf-8')
            (self.root / 'index.html').unlink()
            (self.root / 'index.html').symlink_to(outside)
            self.assertNotEqual(self.check().returncode, 0)

    def test_accepts_an_explicit_custom_pages_prefix(self):
        self.index('<a href="/another-project/notes/guide.html#topic">Read</a>')
        self.write('notes/guide.html', self.page('<h1 id="topic">Guide</h1>'))
        self.assertEqual(self.check('--base-path', '/another-project/').returncode, 0)


if __name__ == '__main__':
    unittest.main()
