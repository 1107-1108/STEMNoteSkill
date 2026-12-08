#!/bin/zsh
set -euo pipefail
cd "$(dirname "$0")"

if [ ! -d .venv ]; then
  python3 -m venv .venv
fi
.venv/bin/pip install --upgrade pip
.venv/bin/pip install pypdf reportlab

if [ ! -d node_modules/katex ] || [ ! -d node_modules/puppeteer-core ]; then
  npm install
fi

echo "Setup complete. Build with: ./build.sh input.md output.pdf"
