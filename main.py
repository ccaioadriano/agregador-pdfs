import PyPDF2
import os
import shutil

merger = PyPDF2.PdfMerger()

if not os.path.exists("pdfs") or not os.listdir("pdfs"):
    print("A pasta 'pdfs' não foi encontrada ou está vazia.")
    caminho_origem = input("Digite o caminho da pasta onde estão os PDFs: ")
    
    if os.path.exists(caminho_origem):
        os.makedirs("pdfs")
        files = os.listdir(caminho_origem)
        for arquivo in files:
            if arquivo.lower().endswith(".pdf"):
                shutil.copy(os.path.join(caminho_origem, arquivo), "pdfs")
    else:
        print("Caminho inválido.")
        exit()

lista_arquivos = os.listdir("pdfs")
if not lista_arquivos:
    print("Não há arquivos PDF na pasta 'pdfs'.")
    exit()

lista_arquivos.sort()

arquivo_saida = "PDF_Final.pdf"

print("Iniciando a junção...")

for arquivo in lista_arquivos:
    if ".pdf" in arquivo and arquivo != arquivo_saida:
        caminho_completo = os.path.join("pdfs", arquivo)
        try:
            merger.append(caminho_completo)
            print(f"Adicionado: {arquivo}")
        except Exception as e:
            print(f"ERRO ao adicionar {arquivo}: {e} - Pulando arquivo.")

caminho_saida = os.path.join("pdfs", arquivo_saida)
merger.write(caminho_saida)
merger.close() # Boa prática: fechar o objeto merger

print(f"Concluído! Arquivo salvo em: {caminho_saida}")