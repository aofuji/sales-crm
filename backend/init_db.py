#!/usr/bin/env python3
"""
Script para criar as tabelas do banco de dados
Executa o script de init_db.py do backend
"""

import subprocess
import sys
import os

backend_dir = os.path.join(os.path.dirname(__file__), 'backend')

if __name__ == "__main__":
    os.chdir(backend_dir)
    exec(open('init_db.py').read())
