#!/usr/bin/env python3
"""Check a static site's local references without network access or writes."""
import argparse
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

IGNORED = {'.git', '.agents', '.worktrees', 'node_modules', '.venv'}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.links = []
        self.labels = []
        self.issues = []
        self.language = ''
        self.titles = []
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        line = self.getpos()[0]
        if tag == 'html':
            self.language = attrs.get('lang') or ''
        if tag == 'title':
            self.titles.append('')
            self.in_title = True
        if attrs.get('id'):
            self.ids.append(attrs['id'])
        for key in ('href', 'src'):
            if key in attrs and attrs[key] is not None:
                self.links.append((line, attrs[key]))
        if attrs.get('srcset') and not attrs['srcset'].lstrip().startswith('data:'):
            for candidate in attrs['srcset'].split(','):
                fields = candidate.split()
                if fields:
                    self.links.append((line, fields[0]))
        for key in ('aria-labelledby', 'aria-describedby'):
            for label in (attrs.get(key) or '').split():
                self.labels.append((line, key, label))
        if tag == 'img' and 'alt' not in attrs:
            self.issues.append(f'line {line}: image is missing an alt attribute')

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False

    def handle_data(self, text):
        if self.in_title:
            self.titles[-1] += text


def inside(path, root):
    return path == root or root in path.parents


def visible_files(root, suffixes):
    return sorted(p for p in root.rglob('*') if p.is_file()
                  and p.suffix.lower() in suffixes
                  and not any(part in IGNORED for part in p.relative_to(root).parts))


def validate(root, selected=None, base_path='/ai-learning/'):
    root = root.resolve()
    base_path = '/' + base_path.strip('/') + '/' if base_path.strip('/') else '/'
    issues = []
    cache = {}

    def parse(path):
        if path not in cache:
            page = Page()
            page.feed(path.read_text(encoding='utf-8'))
            page.close()
            cache[path] = page
        return cache[path]

    paths = [(root / p).resolve() for p in selected] if selected else [p.resolve() for p in visible_files(root, {'.html', '.htm'})]
    if not paths:
        return ['No HTML pages found in the selected site root.'], 0
    for path in paths:
        if not inside(path, root):
            issues.append(f'Selected page escapes the site root: {path.name}')
            continue
        label = str(path.relative_to(root))
        if not path.is_file():
            issues.append(f'{label}: selected page does not exist')
            continue
        try:
            page = parse(path)
        except (OSError, UnicodeError) as error:
            issues.append(f'{label}: cannot read HTML: {error}')
            continue
        issues.extend(f'{label}: {issue}' for issue in page.issues)
        if not page.language.strip():
            issues.append(f'{label}: html language is missing')
        if len(page.titles) != 1 or not page.titles[0].strip():
            issues.append(f'{label}: expected one nonempty page title')
        for identifier, count in Counter(page.ids).items():
            if count > 1:
                issues.append(f'{label}: duplicate id {identifier!r}')
        for line, attribute, identifier in page.labels:
            if identifier not in page.ids:
                issues.append(f'{label}: line {line}: {attribute} refers to missing id {identifier!r}')
        for line, value in page.links:
            prefix = f'{label}: line {line}: '
            try:
                url = urlsplit(value)
            except ValueError:
                issues.append(prefix + f'invalid URL {value!r}')
                continue
            if url.scheme or url.netloc:
                continue
            local_path = unquote(url.path)
            if local_path.startswith('/'):
                if not local_path.startswith(base_path):
                    issues.append(prefix + f'absolute URL loses the Pages prefix {base_path!r}: {value!r}')
                    continue
                target = (root / local_path[len(base_path):]).resolve()
            else:
                target = (path.parent / local_path).resolve() if local_path else path
            if not inside(target, root):
                issues.append(prefix + f'local URL escapes the site root: {value!r}')
                continue
            if target.is_dir():
                target = (target / 'index.html').resolve()
            if not inside(target, root):
                issues.append(prefix + f'local target resolves outside the site root: {value!r}')
                continue
            if not target.is_file():
                issues.append(prefix + f'missing local target: {value!r}')
                continue
            if url.fragment and target.suffix.lower() in {'.html', '.htm'}:
                try:
                    if unquote(url.fragment) not in parse(target).ids:
                        issues.append(prefix + f'missing HTML anchor: {value!r}')
                except (OSError, UnicodeError) as error:
                    issues.append(prefix + f'cannot inspect target HTML: {error}')
    for path in visible_files(root, {'.svg'}):
        if not inside(path.resolve(), root):
            issues.append(f'{path.name}: SVG resolves outside the site root')
            continue
        try:
            ET.parse(path)
        except (ET.ParseError, OSError) as error:
            issues.append(f'{path.relative_to(root)}: invalid SVG: {error}')
    return issues, len(paths)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, required=True, help='Explicit repository/site root; this command never writes files.')
    parser.add_argument('--base-path', default='/ai-learning/', help='GitHub Pages URL prefix (default: /ai-learning/).')
    parser.add_argument('pages', nargs='*', help='Optional HTML paths relative to root. Otherwise check all site HTML.')
    args = parser.parse_args()
    if not args.root.is_dir():
        parser.error('Site root must be an existing directory.')
    issues, count = validate(args.root, args.pages, args.base_path)
    if issues:
        for issue in issues:
            print('ERROR:', issue)
        print(f'Failed: {len(issues)} issue(s) across {count} selected HTML page(s).')
        return 1
    print(f'PASS: {count} HTML page(s), local references, metadata, and SVG syntax.')
    print('Not checked: external URLs, source accuracy, CSS assets, JavaScript behavior, and visual layout.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
