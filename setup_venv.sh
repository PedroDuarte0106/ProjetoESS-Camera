#!/usr/bin/env bash
set -euo pipefail

if command -v python3.10 >/dev/null 2>&1; then
  PYTHON_BIN="python3.10"
elif [ -x /opt/homebrew/bin/python3.10 ]; then
  PYTHON_BIN="/opt/homebrew/bin/python3.10"
else
  echo "Python 3.10 nao encontrado."
  echo "macOS: brew install python@3.10"
  echo "Linux: instala o pacote python3.10 e python3.10-venv"
  exit 1
fi

if [ -d venv310 ] && [ ! -x venv310/bin/python ]; then
  echo "Existe uma pasta venv310, mas ela nao parece funcionar neste sistema."
  echo "Renomeia-a primeiro, por exemplo: mv venv310 venv310_antigo"
  echo "Depois corre novamente: ./setup_venv.sh"
  exit 1
fi

"$PYTHON_BIN" -m venv venv310
source venv310/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
