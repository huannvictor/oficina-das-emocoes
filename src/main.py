import os
import sys
from src.utils import setup_logging, garantir_pastas
from src.core import extrair_dados_pedidos, organizar_por_divulgador

def main():
    # Caminhos padrão
    PASTA_INPUT = "data/input"
    PASTA_OUTPUT = "data/output"
    
    # Inicializa logs
    logger = setup_logging()
    
    # Garante que as pastas básicas existam
    garantir_pastas([PASTA_INPUT, PASTA_OUTPUT])
    
    logger.info("--- Iniciando Processamento 'Oficina das Emoções' ---")
    
    # Verifica se há arquivos na entrada
    arquivos_input = [f for f in os.listdir(PASTA_INPUT) if f.lower().endswith('.pdf')]
    
    if not arquivos_input:
        logger.warning(f"Nenhum arquivo PDF encontrado em '{PASTA_INPUT}'.")
        logger.info("Por favor, insira os arquivos PDF na pasta 'data/input' e execute novamente.")
        return

    # 1. Extração de Quantidades
    logger.info("Fase 1: Extraindo quantidades e gerando relatório...")
    extrair_dados_pedidos(PASTA_INPUT, PASTA_OUTPUT)
    
    # 2. Organização por Divulgador
    logger.info("Fase 2: Organizando arquivos por divulgador...")
    organizar_por_divulgador(PASTA_INPUT, PASTA_OUTPUT)
    
    logger.info("--- Processamento Concluído com Sucesso! ---")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProcesso interrompido pelo usuário.")
    except Exception as e:
        print(f"\nErro crítico na execução: {e}")
        sys.exit(1)
