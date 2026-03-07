# 📄 Extrator Inteligente de PDFs (Notas Fiscais)

Um sistema de backend robusto desenvolvido em Python para extração automatizada de dados de Notas Fiscais. O projeto utiliza uma arquitetura de dupla camada (Híbrida): tenta realizar a extração ultrarrápida de texto nativo do PDF e, caso identifique um documento escaneado ou ilegível, aciona automaticamente um motor de OCR equipado com filtros de visão computacional.

## 🚀 Principais Funcionalidades

* **Extração Híbrida (Fallback System):** Uso integrado de `PyPDF2` (para texto nativo) e `Tesseract OCR` (para imagens).
* **Visão Computacional Automática:** Aplicação iterativa de múltiplos filtros de imagem (Pillow) para resgatar dados ilegíveis em PDFs de baixa qualidade.
* **Cross-Platform:** O módulo de configuração detecta automaticamente o sistema operacional (Windows ou macOS) e roteia os binários do sistema sem necessidade de alteração no código.
* **Modularidade e Clean Code:** Código arquitetado com separação clara de responsabilidades (Configuração, Utilitários, Motor de Texto, Motor de Imagem e Expressões Regulares).

## 📂 Arquitetura do Projeto

O projeto foi refatorado em módulos focados para facilitar a manutenção e escalabilidade:

* `main.py`: Orquestrador central que varre os diretórios e gerencia o fluxo de extração.
* `config.py`: Gestão de variáveis de ambiente e caminhos de sistema dinâmicos (`platform` e `os`).
* `text_pdf.py`: Motor principal para leitura de PDFs pesquisáveis/selecionáveis.
* `image_pdf.py`: Motor de fallback (OCR + Filtros de Imagem) para PDFs escaneados.
* `utilities.py`: Funções auxiliares de limpeza de dados, formatação de datas e processamento de imagens.
* `Extracao.py`: Módulo de Expressões Regulares (Regex) customizadas para captura precisa de CNPJs, Valores, Pedidos, etc.

## 🛠️ Pré-requisitos (Motores do Sistema)

Como o projeto lida com manipulação de imagens e OCR, **é obrigatório** ter os seguintes motores instalados no seu sistema operacional antes de rodar o código.

### Para usuários macOS (Apple Silicon / Intel)
Utilize o [Homebrew](https://brew.sh/) no terminal:
```bash
brew install poppler
brew install tesseract tesseract-lang
```

### Para usuários Windows
1. **Poppler:** Baixe os binários do [Poppler for Windows](https://github.com/oschwartz10612/poppler-windows/releases/) e extraia na pasta `AppData\Local\Programs`. O sistema detectará automaticamente via variável de ambiente.
2. **Tesseract:** Baixe e instale o [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki), lembrando de marcar o pacote de idioma Português (`por`) durante a instalação.

## 📦 Instalação do Ambiente Python

Clone este repositório, configure o ambiente virtual e instale as dependências:

**1. Crie e ative o ambiente virtual:**

No macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```

No Windows:
```bash
python -m venv .venv
.venv\Scripts\activate
```

**2. Instale os pacotes via pip:**
```bash
pip install -r requirements.txt
```

## ⚙️ Como Organizar os Arquivos e Usar

A lógica de processamento foi desenhada para ler lotes de arquivos organizados em **subpastas**. 

1. Certifique-se de que seus arquivos `.pdf` estejam dentro de uma subpasta dentro da pasta principal `PDFs`.
   * ✅ **Correto:** `PDFs/Lote_Janeiro/nota1.pdf`
   * ❌ **Incorreto:** `PDFs/nota1.pdf` (Arquivos soltos na raiz serão ignorados).

2. Execute o orquestrador principal:
```bash
python main.py
```

3. O terminal exibirá o log em tempo real (indicando o status de leitura de cada arquivo) e, ao final, imprimirá uma lista de dicionários contendo os dados estruturados, prontos para serem integrados a um Banco de Dados ou Frontend.

---
*Desenvolvido com foco em automação corporativa, segurança de dados e otimização de fluxos de trabalho.*