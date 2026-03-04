import os
import re
import logging
from datetime import datetime

def setup_logging(log_dir="logs"):
    """Configura o sistema de logging"""
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
        
    log_filename = f"execucao_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
    log_path = os.path.join(log_dir, log_filename)
    
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler(log_path, encoding='utf-8'),
            logging.StreamHandler()
        ]
    )
    logging.info("Sistema de logs iniciado.")
    return logging.getLogger()

def limpar_nome_pasta(nome):
    """Remove caracteres inválidos para nome de pastas"""
    return re.sub(r'[<>:"/\\|?*]', '', str(nome)).strip()

def garantir_pastas(lista_pastas):
    """Garante que as pastas fornecidas existam"""
    for pasta in lista_pastas:
        if not os.path.exists(pasta):
            os.makedirs(pasta)
            logging.info(f"Pasta criada: {pasta}")
