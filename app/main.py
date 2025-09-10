import os

from fastapi import FastAPI, HTTPException

from fastapi.responses import RedirectResponse

from app.core import (
    convert_pdf_to_rgb_pages,
    convert_pdf_to_pdfa,
    add_metadata,
    compress_pdf
)

from app.schemas import (
    AllBase64PDFToPDFARequest,
    Base64PDFToPDFARequest,
    Base64PDFToIMGRequest,
    Base64PDFAddMetadataRequest,
    Base64PDFCompressionRequest,
    Base64PDFResponse
)


ICC_PROFILE_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'sRGB2014.icc')

app = FastAPI()


@app.get("/", include_in_schema=False)
def root():
    return RedirectResponse(url="/docs")


@app.post("/all_base64_pdf_to_pdfa", response_model=Base64PDFResponse)
def all_base64_pdf_to_pdfa(payload: AllBase64PDFToPDFARequest):

    try:

        # Definir variável Base64
        pdf_base64 = payload.file_base64

        # Verifica se compression_mode e o image_mode estão ativados
        if payload.compression_mode == True and payload.image_mode == True:
            pdf_base64 = convert_pdf_to_rgb_pages(pdf_base64, 48)
        elif payload.compression_mode == False and payload.image_mode == True:
            pdf_base64 = convert_pdf_to_rgb_pages(pdf_base64)
        elif payload.compression_mode == True and payload.image_mode == False:
            pdf_base64 = compress_pdf(pdf_base64)

        # Converte para PDF/A
        pdfa_base64 = convert_pdf_to_pdfa(pdf_base64, ICC_PROFILE_PATH)

        # Adiciona metadados ao PDF/A
        pdfa_base64 = add_metadata(pdfa_base64,
                                   payload.title,
                                   payload.author,
                                   payload.subject,
                                   payload.keywords,
                                   payload.creator,
                                   payload.producer)

        # Retorna Base64
        return Base64PDFResponse(file_base64=pdfa_base64)

    except Exception as e:

        # Log do erro
        # print(f"Erro durante conversão: {str(e)}")

        # Retorna erro HTTP 400 com mensagem
        raise HTTPException(status_code=400, detail="Erro ao converter o PDF para PDF/A.")


@app.post("/base64_pdf_to_pdfa", response_model=Base64PDFResponse)
def base64_pdf_to_pdfa(payload: Base64PDFToPDFARequest):

    try:

        # Definir variável Base64
        pdf_base64 = payload.file_base64

        # Converte para PDF/A
        pdfa_base64 = convert_pdf_to_pdfa(pdf_base64, ICC_PROFILE_PATH)

        # Retorna Base64
        return Base64PDFResponse(file_base64=pdfa_base64)

    except Exception as e:

        # Log do erro
        # print(f"Erro durante conversão: {str(e)}")

        # Retorna erro HTTP 400 com mensagem
        raise HTTPException(status_code=400, detail="Erro ao converter o PDF para PDF/A.")


@app.post("/base64_pdf_compression", response_model=Base64PDFResponse)
def base64_pdf_compression(payload: Base64PDFCompressionRequest):

    try:

        # Definir variável Base64
        pdf_base64 = payload.file_base64

        # Comprime PDF
        pdf_base64 = compress_pdf(pdf_base64)

        # Retorna Base64
        return Base64PDFResponse(file_base64=pdf_base64)

    except Exception as e:

        # Log do erro
        # print(f"Erro durante compressão: {str(e)}")

        # Retorna erro HTTP 400 com mensagem
        raise HTTPException(status_code=400, detail="Erro ao comprimir PDF.")


@app.post("/base64_pdf_to_img", response_model=Base64PDFResponse)
def base64_pdf_to_img(payload: Base64PDFToIMGRequest):

    try:

        # Definir variável Base64
        pdf_base64 = payload.file_base64

        # Transforma pdf em imagem
        pdf_base64 = convert_pdf_to_rgb_pages(pdf_base64)

        # Retorna Base64
        return Base64PDFResponse(file_base64=pdf_base64)

    except Exception as e:

        # Log do erro
        # print(f"Erro durante conversão: {str(e)}")

        # Retorna erro HTTP 400 com mensagem
        raise HTTPException(status_code=400, detail="Erro ao converter o PDF para IMG.")


@app.post("/base64_pdf_add_metadata", response_model=Base64PDFResponse)
def base64_pdf_add_metadata(payload: Base64PDFAddMetadataRequest):

    try:

        # Definir variável Base64
        pdf_base64 = payload.file_base64

        # Adiciona metadados ao PDF
        pdf_base64 = add_metadata(pdf_base64,
                                  payload.title,
                                  payload.author,
                                  payload.subject,
                                  payload.keywords,
                                  payload.creator,
                                  payload.producer)

        # Retorna Base64
        return Base64PDFResponse(file_base64=pdf_base64)

    except Exception as e:

        # Log do erro
        # print(f"Erro durante adição: {str(e)}")

        # Retorna erro HTTP 400 com mensagem
        raise HTTPException(status_code=400, detail="Erro ao adicionar metadatos ao PDF.")
