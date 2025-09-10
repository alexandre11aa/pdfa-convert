import io
import os
import fitz
import shutil
import subprocess

from PIL import Image

from app.utils import convert_PDF_to_base64, convert_base64_to_PDF


def convert_pdf_to_pdfa(base64_string: str, icc_profile: str) -> str:
    '''
    Converte um PDF em Base64 para PDF/A com ICC Profile
    '''

    try:

        # Diretório onde tudo será salvo
        base_path = os.path.join(os.getcwd(), 'temp')
        os.makedirs(base_path, exist_ok=True)

        input_pdf_path = os.path.join(base_path, f"input.pdf")
        output_pdf_path = os.path.join(base_path, f"output_pdfa.pdf")
        pdps_path = os.path.join(base_path, f"PDFA_def.ps")
        icc_filename = os.path.basename(icc_profile)
        icc_temp_path = os.path.join(base_path, f"{icc_filename}")

        # Salva o PDF recebido em disco
        pdf_buffer = convert_base64_to_PDF(base64_string)
        with open(input_pdf_path, "wb") as f:
            f.write(pdf_buffer.read())

        # Copia ICC para o diretório de trabalho
        shutil.copy(icc_profile, icc_temp_path)

        # Cria arquivo PDFA_def.ps
        with open(pdps_path, "w") as f:
            f.write(f"""%!
                % PDF/A OutputIntent para sRGB IEC61966-2.1
                <<
                /OutputIntents [
                    <<
                    /Type /OutputIntent
                    /S /GTS_PDFA1
                    /OutputConditionIdentifier (sRGB IEC61966-2.1)
                    /Info (sRGB IEC61966-2.1)
                    /DestOutputProfile ({icc_temp_path}) (r) file
                    >>
                ]
                >> setdistillerparams
            """)

        # Ghostscript
        command = [
            'gs',
            '-dNOSAFER',
            '-dPDFA=2',
            '-dPDFACompatibilityPolicy=1',
            '-dBATCH',
            '-dNOPAUSE',
            '-sDEVICE=pdfwrite',
            '-dPDFSETTINGS=/prepress',
            '-dCompatibilityLevel=1.7',
            '-dEmbedAllFonts=true',
            '-dSubsetFonts=true',
            '-dDetectDuplicateImages=true',
            '-sColorConversionStrategy=UseDeviceIndependentColor',
            f'-sDefaultRGBProfile={icc_temp_path}',
            f'-sOutputFile={output_pdf_path}',
            pdps_path,
            input_pdf_path
        ]

        # Roda subprocessos
        subprocess.run(command, check=True)

        # Lê o PDF/A gerado e converte para Base64 usando sua função
        with open(output_pdf_path, "rb") as f:
            pdfa_bytes = f.read()

        pdfa_buffer = io.BytesIO(pdfa_bytes)

        return convert_PDF_to_base64(pdfa_buffer)

    finally:

        # Remove todo o diretório 'temporario'
        shutil.rmtree(base_path, ignore_errors=True)


def compress_pdf(base64_string: str):

    try:

        pdf_buffer = convert_base64_to_PDF(base64_string)

        base_path = os.path.join(os.getcwd(), 'temp')
        os.makedirs(base_path, exist_ok=True)

        input_pdf_path = os.path.join(base_path, f"input.pdf")
        output_pdf_path = os.path.join(base_path, f"output_pdf.pdf")

        pdf_buffer = convert_base64_to_PDF(base64_string)
        with open(input_pdf_path, "wb") as f:
            f.write(pdf_buffer.read())

        command = [
            "gs",
            "-sDEVICE=pdfwrite",
            "-dCompatibilityLevel=1.4",
            "-dPDFSETTINGS=/screen",
            "-dNOPAUSE",
            "-dQUIET",
            "-dBATCH",
            f"-sOutputFile={output_pdf_path}",
            input_pdf_path
        ]

        subprocess.run(command, check=True)

        with open(output_pdf_path, "rb") as f:
            pdfa_bytes = f.read()

        pdfa_buffer = io.BytesIO(pdfa_bytes)

        return convert_PDF_to_base64(pdfa_buffer)

    finally:

        shutil.rmtree(base_path, ignore_errors=True)


def convert_pdf_to_rgb_pages(base64_string: str,
                             dpi: int = 72) -> str:
    '''
    Converter PDF comúm em PDF com páginas em imagens RGB
    '''

    pdf_buffer = convert_base64_to_PDF(base64_string)

    doc = fitz.open(stream=pdf_buffer.getvalue(), filetype="pdf")

    # Qualidade da Imagem: (dpi < 100: Baixa ; 100 <= dpi <= 144: Média ; dpi > 144: Alta)
    zoom = dpi / 72  # 72 é o padrão

    mat = fitz.Matrix(zoom, zoom)

    images = []
    for page in doc:
        pix = page.get_pixmap(matrix=mat, colorspace=fitz.csRGB)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        images.append(img)

    pdf_output = io.BytesIO()

    if images:
        images[0].save(pdf_output,
                    format="PDF",
                    save_all=True,
                    append_images=images[1:],
                    resolution=dpi,
                    quality=85)  # Salva como PDF com imagens RGB

    return convert_PDF_to_base64(pdf_output)


def add_metadata(base64_string: str,
                 title: str = 'PDF para PDF/A',
                 author: str = 'Ferramenta-PDF-A',
                 subject: str = 'Ferramenta de conversão de PDF para PDF/A.',
                 keywords: str = 'PDF, PDF/A, Conversor',
                 creator: str = 'Centro Universitário de Patos',
                 producer: str = 'Ferramenta-PDF-A') -> str:
    """
    Adiciona metadados ao PDF.
    """

    pdf_buffer = convert_base64_to_PDF(base64_string)

    doc = fitz.open(stream=pdf_buffer.getvalue(), filetype="pdf")

    doc.set_metadata({
        'title': title,
        'author': author,
        'subject': subject,
        'keywords': keywords,
        'creator': creator,
        'producer': producer
    })

    pdf_output = io.BytesIO()

    doc.save(pdf_output)

    return convert_PDF_to_base64(pdf_output)
