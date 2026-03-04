import os
import re
import shutil
import logging
import pandas as pd
import pdfplumber
from pypdf import PdfReader
from src.utils import limpar_nome_pasta

def extrair_dados_pedidos(pasta_entrada, pasta_saida):
    """Extrai dados de pedidos de arquivos PDF e gera um relatório Excel"""
    dados_extraidos = []
    
    arquivos = [f for f in os.listdir(pasta_entrada) if f.lower().endswith('.pdf')]
    logging.info(f"Encontrados {len(arquivos)} arquivos para extração.")

    for arquivo in arquivos:
        caminho_completo = os.path.join(pasta_entrada, arquivo)
        
        try:
            with pdfplumber.open(caminho_completo) as pdf:
                pagina = pdf.pages[0]
                texto = pagina.extract_text()
                
                # Extração de Código
                match_cod = re.search(r"Cód:\s*([\d\.]+)", texto)
                codigo = match_cod.group(1) if match_cod else "ND"

                # Extração de Divulgador
                match_divulgador = re.search(r"Divulgador:\s*(.+)", texto)
                divulgador = match_divulgador.group(1).strip() if match_divulgador else "Não encontrado"
                
                # Extração de Escola
                match_escola = re.search(r"Nome:\s*(.+?)\s+CNPJ", texto)
                escola = match_escola.group(1).strip() if match_escola else "Não encontrado"
                
                # Extração de Quantidade
                match_qtd = re.search(r"Totais\s+(\d+)", texto)
                quantidade = int(match_qtd.group(1)) if match_qtd else 0

                dados_extraidos.append({
                    "Cód": codigo,
                    "Divulgador": divulgador,
                    "Escola": escola,
                    "Quantidade": quantidade
                })
                logging.info(f"Extraído: {codigo} - {escola}")

        except Exception as e:
            logging.error(f"Erro ao ler {arquivo}: {e}")

    if dados_extraidos:
        df = pd.DataFrame(dados_extraidos)
        colunas_ordenadas = ["Cód", "Divulgador", "Escola", "Quantidade"]
        df = df[colunas_ordenadas]
        
        caminho_relatorio = os.path.join(pasta_saida, "relatorio_quantidades.xlsx")
        df.to_excel(caminho_relatorio, index=False)
        logging.info(f"Relatório gerado em: {caminho_relatorio}")
        return caminho_relatorio
    
    logging.warning("Nenhum dado foi extraído para gerar o relatório.")
    return None

def organizar_por_divulgador(pasta_entrada, pasta_saida_base):
    """Organiza PDFs em pastas baseadas no nome do divulgador"""
    arquivos = [f for f in os.listdir(pasta_entrada) if f.lower().endswith('.pdf')]
    logging.info(f"Iniciando organização de {len(arquivos)} arquivos.")

    for arquivo in arquivos:
        caminho_completo = os.path.join(pasta_entrada, arquivo)
        
        try:
            leitor = PdfReader(caminho_completo)
            if len(leitor.pages) > 0:
                texto_pagina = leitor.pages[0].extract_text()
                match = re.search(r"Divulgador:\s*(.+)", texto_pagina)
                
                if match:
                    nome_divulgador = match.group(1).strip()
                    nome_pasta = limpar_nome_pasta(nome_divulgador)
                    caminho_pasta_divulgador = os.path.join(pasta_saida_base, "revistas_cartazes", nome_pasta)
                    
                    if not os.path.exists(caminho_pasta_divulgador):
                        os.makedirs(caminho_pasta_divulgador)
                        logging.info(f"Pasta de divulgador criada: {nome_pasta}")
                    
                    # Copia o arquivo em vez de mover, para manter o input íntegro (padrão de segurança)
                    destino = os.path.join(caminho_pasta_divulgador, arquivo)
                    shutil.copy2(caminho_completo, destino)
                    logging.info(f"Copiado: '{arquivo}' -> '{nome_pasta}'")
                else:
                    logging.warning(f"Divulgador não encontrado no arquivo: {arquivo}")
            else:
                logging.warning(f"Arquivo vazio: {arquivo}")

        except Exception as e:
            logging.error(f"Erro ao organizar {arquivo}: {e}")
