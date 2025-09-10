from pydantic import BaseModel


class AllBase64PDFToPDFARequest(BaseModel):
    """
    Requisição para conversão COMPLETA de PDF para PDF/A, recebendo o PDF em base64.
    """

    file_base64: str
    compression_mode: bool
    image_mode: bool
    title: str
    author: str
    subject: str
    keywords: str
    creator: str
    producer: str


class Base64PDFToPDFARequest(BaseModel):
    """
    Requisição para conversão de PDF para PDF/A, recebendo o PDF em base64.
    """

    file_base64: str


class Base64PDFCompressionRequest(BaseModel):
    """
    Requisição para compressão de um PDF em base64.
    """

    file_base64: str


class Base64PDFToIMGRequest(BaseModel):
    """
    Requisição para conversão de PDF para imagens (PNG, JPEG, etc.) em base64.
    """

    file_base64: str


class Base64PDFAddMetadataRequest(BaseModel):
    """
    Requisição para adicionar metadados em PDF em base64.
    """

    file_base64: str
    title: str
    author: str
    subject: str
    keywords: str
    creator: str
    producer: str


class Base64PDFResponse(BaseModel):
    """
    Resposta contendo um arquivo PDF em base64 após o processamento.
    """

    file_base64: str  # Arquivo PDF resultante em base64
