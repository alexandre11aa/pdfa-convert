# 📄 PDF to PDF/A Converter API

Esta é uma API construída com **FastAPI** que converte arquivos PDF para o formato **PDF/A**, utilizando **Ghostscript** e **PyMuPDF (fitz)**. Ideal para arquivamento de documentos com conformidade legal e técnica.

A aplicação é containerizada com **Docker**, garantindo fácil deploy e reprodutibilidade do ambiente.

---

## 🚀 Funcionalidades

- ✅ Recebe um PDF (em base64) via requisição POST.
- 🔄 Converte o PDF para o padrão PDF/A.
- 📤 Retorna o novo PDF/A também codificado em base64.
- 🐳 Pronto para rodar via Docker/Docker Compose.

---

## 🧰 Tecnologias utilizadas

- [FastAPI](https://fastapi.tiangolo.com/)
- [Ghostscript](https://www.ghostscript.com/)
- [PyMuPDF (fitz)](https://pymupdf.readthedocs.io/)
- [Docker](https://www.docker.com/)
- [Docker Compose](https://docs.docker.com/compose/)

---

## 📦 Estrutura do Projeto

```bash
├── app
│ ├── core.py
│ ├── main.py
│ ├── schemas.py
│ └── utils.py
├── data
│ └── sRGB2014.icc
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## ⚙️ Como rodar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/pdfa-converter-api.git
cd pdfa-converter-api
```

### 2. Subir os containers com Docker Compose

```bash
docker-compose up --build
```

A API estará disponível em: http://localhost:5000/docs
