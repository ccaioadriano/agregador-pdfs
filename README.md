# Agregador de PDFs

Este é um utilitário simples e eficiente escrito em Python para mesclar múltiplos arquivos PDF em um único documento consolidado.

## 🚀 Funcionalidades

- **Mesclagem Automática**: Procura automaticamente por arquivos PDF na pasta `pdfs`.
- **Ordenação Alfabética**: Organiza os arquivos em ordem alfabética antes de mesclar, garantindo a sequência correta.
- **Importação Inteligente**: Se a pasta `pdfs` não existir, o sistema pergunta onde estão seus arquivos e os copia automaticamente para você.
- **Tratamento de Erros**: Identifica e avisa caso algum arquivo esteja corrompido ou protegido, sem interromper o processo dos demais (se implementado o `try/except`).
- **Seguro**: Ignora automaticamente o arquivo de saída (`PDF_Final.pdf`) para evitar loops infinitos de mesclagem.

## 📋 Pré-requisitos

Antes de começar, você precisará ter instalado:

- [Python](https://www.python.org/downloads/) (versão 3.6 ou superior)

## 🔧 Instalação

1. Clone ou baixe este repositório.
2. Abra o terminal na pasta do projeto.
3. Instale as dependências necessárias:

```bash
pip install PyPDF2 pycryptodome
```

> **Nota**: A biblioteca `pycryptodome` é necessária para processar PDFs que possuem criptografia (mesmo que apenas metadados de proteção AES).

## 📦 Como Usar

1. **Execute o script**:

```bash
python main.py
```

2. **Siga as instruções**:
   - Se a pasta `pdfs/` já existir e tiver arquivos, o programa vai mesclar tudo e gerar o `PDF_Final.pdf` lá dentro.
   - Se a pasta `pdfs/` **não** existir, o programa vai pedir para você digitar o caminho de uma pasta no seu computador onde estão os PDFs. Ele copiará os arquivos e fará a mesclagem.

3. **Resultado**:
   - O arquivo final será salvo em `pdfs/PDF_Final.pdf`.

## 🛡️ Resolução de Problemas Comuns

- **Arquivos fora de ordem**: O script ordena alfabeticamente. Renomeie seus arquivos como "01_Inicio.pdf", "02_Meio.pdf" para forçar uma ordem específica.

## 🤝 Contribuição

Sinta-se à vontade para sugerir melhorias ou reportar problemas!

