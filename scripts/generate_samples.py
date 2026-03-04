from reportlab.pdfgen import canvas
import os

def create_sample_pdf(filename, divulgador, escola, cod, qtd):
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    c = canvas.Canvas(filename)
    c.drawString(100, 750, f"Cód: {cod}")
    c.drawString(100, 730, f"Divulgador: {divulgador}")
    c.drawString(100, 710, f"Nome: {escola}    CNPJ: 00.000.000/0001-00")
    c.drawString(100, 650, f"Totais {qtd}")
    c.save()

# Gerar 3 arquivos de exemplo
create_sample_pdf("data/sample/ESCOLA_EXEMPLO_1.pdf", "Divulgador Teste A", "Escola de Artes de Exemplo", "001.001", "150")
create_sample_pdf("data/sample/ESCOLA_EXEMPLO_2.pdf", "Divulgador Teste B", "Centro Educacional Ficticio", "002.002", "200")
create_sample_pdf("data/sample/ESCOLA_EXEMPLO_3.pdf", "Divulgador Teste A", "Instituto de Testes", "001.002", "75")

print("PDFs de exemplo gerados com sucesso!")
