import io
import base64


def convert_PDF_to_base64(pdf_buffer: io.BytesIO) -> str:
    '''
    Converte um buffer de bytes (como io.BytesIO) em uma string Base64.
    '''

    pdf_buffer.seek(0)

    base64_string = base64.b64encode(pdf_buffer.read()).decode('utf-8')

    return base64_string


def convert_base64_to_PDF(base64_string: str) -> io.BytesIO:
    '''
    Converte uma string Base64 em um buffer de bytes (PDF em memória).
    '''

    pdf_bytes = base64.b64decode(base64_string)

    buffer = io.BytesIO(pdf_bytes)

    return buffer
