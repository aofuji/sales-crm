#!/usr/bin/env python3
"""
Script para rodar a aplicação CRM Backend
"""

import os
import sys

if __name__ == "__main__":
    from main import app
    import uvicorn
    
    print("🚀 Iniciando CRM API...")
    print("📱 Acesse: http://localhost:8000")
    print("📚 Docs: http://localhost:8000/docs")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
