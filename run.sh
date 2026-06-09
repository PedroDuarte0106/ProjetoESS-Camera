#!/usr/bin/env bash
set -euo pipefail

if [ ! -x venv310/bin/python ]; then
  echo "O venv310 ainda nao esta pronto. Corre primeiro: ./setup_venv.sh"
  exit 1
fi

venv310/bin/python teste.py
