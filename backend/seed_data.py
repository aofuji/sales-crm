#!/usr/bin/env python3
"""
Script para popular o banco de dados com usuários de teste
Executa o script de seed_data.py do backend
"""

import subprocess
import sys
import os

backend_dir = os.path.join(os.path.dirname(__file__), 'backend')

if __name__ == "__main__":
    os.chdir(backend_dir)
    exec(open('seed_data.py').read())
