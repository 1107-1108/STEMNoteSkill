#!/usr/bin/env python3
"""Build a reference-styled handout PDF from a Markdown file.

Pipeline: Markdown -> pandoc HTML (KaTeX) -> Chrome print-to-PDF
-> bottom-left wedge + page numbers overlay -> metadata stripped PDF.
"""

import argparse
import http.server
import os
import re
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
from functools import partial
from pathlib import Path

try:
    from pypdf import PdfReader
except ImportError:
    print(
        'error: pypdf is not installed.\n'
        'Run ./setup.sh (creates .venv) or: pip install pypdf reportlab',
        file=sys.stderr,
    )
    raise SystemExit(1)

BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / 'assets'
FONTS_DIR = BASE_DIR / 'fonts'
NODE_MODULES_DIR = BASE_DIR / 'node_modules'
DEFAULT_CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
WORD_FONTS_DIR = Path(
    '/Applications/Microsoft Word.app/Contents/Resources/DFonts'
)
REQUIRED_FONTS = (
    'Calibri.ttf',
    'Calibri-Bold.ttf',
    'Calibri-Italic.ttf',
    'Calibri-BoldItalic.ttf',
)


def fail(message):
    print(f'error: {message}', file=sys.stderr)
    raise SystemExit(1)


def ensure_dependencies():
    if shutil.which('pandoc') is None:
        fail('pandoc not found. Install pandoc 3.x and retry.')
    if shutil.which('node') is None:
        fail('node not found. Install Node.js and retry.')
    if not (NODE_MODULES_DIR / 'katex').is_dir() or not (
        NODE_MODULES_DIR / 'puppeteer-core'
    ).is_dir():
        fail('node_modules missing. Run ./setup.sh (npm install).')
    if not ASSETS_DIR.joinpath('render.js').is_file():
        fail(f'missing asset: {ASSETS_DIR / "render.js"}')


def ensure_fonts():
    FONTS_DIR.mkdir(parents=True, exist_ok=True)
    missing = [name for name in REQUIRED_FONTS if not (FONTS_DIR / name).is_file()]
    if not missing:
        return
    if not WORD_FONTS_DIR.is_dir():
        fail(
            'Calibri fonts are missing. Copy them into '
            f'{FONTS_DIR} or install Microsoft Word.'
        )
    for name in missing:
        source = WORD_FONTS_DIR / name
        if not source.is_file():
            fail(f'missing font: {source}')
        shutil.copy2(source, FONTS_DIR / name)


def chrome_path():
    path = os.environ.get('CHROME_PATH', DEFAULT_CHROME)
    if not Path(path).is_file():
        fail('Google Chrome not found. Set CHROME_PATH to the Chrome binary.')
    return path


def prepare_markdown(text):
    return re.sub(
        r'^#\s+(Chapter\s+\S+):\s*(.+)$',
        r'# \1&nbsp;&nbsp;&nbsp;&nbsp;\2',
        text,
        count=1,
        flags=re.MULTILINE,
    )


def decorate_html(html):
    html = html.replace(
        '<p><strong>Learning Objectives:</strong></p>',
        '<p class="lo-heading"><strong>Learning Objectives:</strong></p>',
    )
    return re.sub(
        r'(<p class="lo-heading"><strong>Learning Objectives:</strong></p>.*?<ul)',
        r'\1 class="objectives"',
        html,
        count=1,
        flags=re.DOTALL,
    )


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def start_server(directory):
    handler = partial(QuietHandler, directory=str(directory))
    server = socketserver.TCPServer(('127.0.0.1', 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, server.server_address[1]


def run(cmd, env=None):
    result = subprocess.run(cmd, env=env)
    if result.returncode != 0:
        fail(f'command failed: {" ".join(str(part) for part in cmd)}')


def build(input_path, output_path, keep_build):
    ensure_dependencies()
    ensure_fonts()
    chrome = chrome_path()

    source = Path(input_path).expanduser().resolve()
    output = Path(output_path).expanduser().resolve()
    if not source.is_file():
        fail(f'input not found: {source}')
    if not output.parent.is_dir():
        fail(f'output directory not found: {output.parent}')

    build_dir = Path(tempfile.mkdtemp(prefix='.build-', dir=BASE_DIR))
    markdown_path = build_dir / 'handout.md'
    html_path = build_dir / 'handout.html'
    draft_pdf = build_dir / 'handout-draft.pdf'

    markdown_path.write_text(
        prepare_markdown(source.read_text(encoding='utf-8')),
        encoding='utf-8',
    )

    server, port = start_server(BASE_DIR)
    try:
        katex_url = f'http://127.0.0.1:{port}/node_modules/katex/dist/'
        run(
            [
                'pandoc',
                str(markdown_path),
                '-f',
                'markdown',
                '-t',
                'html5',
                '--standalone',
                f'--katex={katex_url}',
                f'--lua-filter={ASSETS_DIR / "filter.lua"}',
                '-H',
                str(ASSETS_DIR / 'header.html'),
                '-o',
                str(html_path),
            ]
        )

        html_path.write_text(
            decorate_html(html_path.read_text(encoding='utf-8')),
            encoding='utf-8',
        )

        env = os.environ.copy()
        env.update(
            BUILD_URL=f'http://127.0.0.1:{port}/{build_dir.name}/handout.html',
            PDF_OUT=str(draft_pdf),
            CHROME_PATH=chrome,
        )
        run(['node', str(ASSETS_DIR / 'render.js')], env=env)

        run(
            [
                sys.executable,
                str(ASSETS_DIR / 'overlay.py'),
                str(draft_pdf),
                str(output),
                str(FONTS_DIR / 'Calibri.ttf'),
            ]
        )
    finally:
        server.shutdown()
        server.server_close()
        if not keep_build:
            shutil.rmtree(build_dir, ignore_errors=True)

    reader = PdfReader(str(output))
    print(f'PDF: {output}')
    print(f'PAGES: {len(reader.pages)}')
    print(f'METADATA: {reader.metadata}')
    return 0


def main():
    parser = argparse.ArgumentParser(
        description='Build a reference-styled handout PDF from Markdown.'
    )
    parser.add_argument('input', help='input Markdown file')
    parser.add_argument('output', help='output PDF file')
    parser.add_argument(
        '--keep-build',
        action='store_true',
        help='keep the intermediate .build-* directory',
    )
    args = parser.parse_args()
    return build(args.input, args.output, args.keep_build)


if __name__ == '__main__':
    raise SystemExit(main())
