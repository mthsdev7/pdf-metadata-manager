import PyPDF2
import fitz  # PyMuPDF
import os
from datetime import datetime
from pdfminer.high_level import extract_text
import tkinter as tk
from tkinter import simpledialog, filedialog, Tk
from PIL import Image # type: ignore
from PIL.ExifTags import TAGS, GPSTAGS # type: ignore
import exifread # type: ignore
from colorama import init, Fore, Back, Style
import tkinter as tk
import PyPDF2

# Inicializa o colorama
init(autoreset=True)

# Função para imprimir uma caixa com texto
def print_box(text, color=Fore.CYAN):
    """Cria uma caixa com texto formatado e colorido"""
    box_width = len(text) + 4
    print(Fore.GREEN + '+' + '-' * (box_width - 2) + '+')
    print(Fore.GREEN + '| ' + color + text + ' ' * (box_width - len(text) - 4) + '|')
    print(Fore.GREEN + '+' + '-' * (box_width - 2) + '+')

def edit_pdf_metadata(file_path):
    """Permite editar os metadados de um PDF com base nas entradas do usuário"""
    root = tk.Tk()
    root.withdraw()  # Esconde a janela principal do Tkinter

    # Lista de campos de metadados que podem ser editados
    fields = ['author', 'title', 'producer', 'created', 'modified', 'subject', 'keywords', 'trapped', 'creator']
    metadata = {}

    # Coleta dados de cada campo
    for field in fields:
        value = simpledialog.askstring("Editar Metadado", f"Digite o novo valor para {field.capitalize()}:")
        if value:
            metadata[field] = value
        else:
            metadata[field] = 'Desconhecido'

    # Salva o PDF com os metadados editados
    new_file_path = file_path.replace('.pdf', '.pdf')
    with open(file_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        pdf_writer = PyPDF2.PdfWriter()

        # Copia as páginas do PDF original
        for page in pdf_reader.pages:
            pdf_writer.add_page(page)

        # Atualiza os metadados
        pdf_writer.add_metadata({
            '/Author': metadata['author'],
            '/Title': metadata['title'],
            '/Producer': metadata['producer'],
            '/CreationDate': metadata['created'],
            '/ModDate': metadata['modified'],
            '/Subject': metadata['subject'],
            '/Keywords': metadata['keywords'],
            '/Trapped': metadata['trapped'],
            '/Creator': metadata['creator']
        })

        # Salva o novo PDF com os metadados editados
        with open(new_file_path, 'wb') as new_file:
            pdf_writer.write(new_file)

    return new_file_path


# Função para extrair metadados de PDF
def get_pdf_metadata(file_path):
    """Extrai metadados de um PDF usando PyPDF2 e PyMuPDF"""
    metadata = {}
    with open(file_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        
        # Verifica se metadata não é None
        if pdf_reader.metadata:
            metadata['author'] = pdf_reader.metadata.get('/Author', 'Desconhecido')
            metadata['title'] = pdf_reader.metadata.get('/Title', 'Desconhecido')
            metadata['subject'] = pdf_reader.metadata.get('/Subject', 'Desconhecido')
            metadata['producer'] = pdf_reader.metadata.get('/Producer', 'Desconhecido')
            metadata['creator'] = pdf_reader.metadata.get('/Creator', 'Desconhecido')
            metadata['created'] = pdf_reader.metadata.get('/CreationDate', 'Desconhecido')
            metadata['modified'] = pdf_reader.metadata.get('/ModDate', 'Desconhecido')
            metadata['keywords'] = pdf_reader.metadata.get('/Keywords', 'Desconhecido')
            metadata['trapped'] = pdf_reader.metadata.get('/Trapped', 'Desconhecido')
        else:
            metadata['author'] = 'Desconhecido'
            metadata['title'] = 'Desconhecido'
            metadata['subject'] = 'Desconhecido'
            metadata['producer'] = 'Desconhecido'
            metadata['creator'] = 'Desconhecido'
            metadata['created'] = 'Desconhecido'
            metadata['modified'] = 'Desconhecido'
            metadata['keywords'] = 'Desconhecido'
            metadata['trapped'] = 'Desconhecido'
        
    # Usando PyMuPDF para informações adicionais
    doc = fitz.open(file_path)
    metadata['num_pages'] = doc.page_count
    metadata['version'] = doc.metadata.get('producer', 'Desconhecido')
    
    # Extração de conteúdo das páginas
    try:
        content = ''
        for page_num in range(doc.page_count):
            page = doc.load_page(page_num)
            content += page.get_text()  # Corrigido para 'page.get_text()'
        metadata['content'] = content if content else 'Conteúdo não encontrado.'
    except Exception as e:
        metadata['content'] = f"Erro ao extrair conteúdo: {e}"
    
    # Extração de modificações (anotações)
    try:
        modifications = []
        for i in range(doc.page_count):
            page = doc.load_page(i)
            annotations = page.annots()  # Correção: Usando 'page.annots()' para pegar anotações
            if annotations:
                for annot in annotations:
                    modifications.append({
                        'type': annot.type,
                        'author': annot.info.get('title', 'Desconhecido'),
                        'creation_date': annot.info.get('creationDate', 'Desconhecido'),
                        'modification_date': annot.info.get('modDate', 'Desconhecido')
                    })
        metadata['modifications'] = modifications if modifications else ['Nenhuma modificação encontrada.']
    except Exception as e:
        metadata['modifications'] = f"Erro ao extrair modificações: {e}"
    
    doc.close()
    
    return metadata


# Função para extrair metadados de imagens
def get_image_metadata(file_path):
    """Extrai metadados de uma imagem usando Pillow"""
    metadata = {}
    try:
        image = Image.open(file_path)
        metadata['format'] = image.format
        metadata['size'] = image.size
        metadata['mode'] = image.mode

        # Extraindo metadados EXIF
        exif_data = image._getexif()
        if exif_data:
            for tag, value in exif_data.items():
                tag_name = TAGS.get(tag, tag)
                # Processa informações específicas como GPS
                if tag_name == "GPSInfo":
                    gps_info = {}
                    for gps_tag in value:
                        sub_tag_name = TAGS.get(gps_tag, gps_tag)
                        gps_info[sub_tag_name] = value[gps_tag]
                    metadata['GPSInfo'] = gps_info
                else:
                    metadata[tag_name] = value
        else:
            metadata['exif'] = "Nenhum dado EXIF encontrado"
    except Exception as e:
        metadata['error'] = f"Erro ao processar a imagem: {e}"
    
    return metadata

# Função para formatar dados GPS
def extract_gps_data(tags):
    """Extrai e converte coordenadas GPS para latitude e longitude decimais"""
    def convert_to_degrees(value):
        """Converte os dados GPS para coordenadas decimais"""
        d, m, s = [float(x.num) / float(x.den) for x in value]
        return d + (m / 60.0) + (s / 3600.0)

    try:
        latitude = convert_to_degrees(tags['GPS GPSLatitude'].values)
        longitude = convert_to_degrees(tags['GPS GPSLongitude'].values)

        # Ajusta para norte/sul e leste/oeste
        if str(tags['GPS GPSLatitudeRef']) == 'S':
            latitude = -latitude
        if str(tags['GPS GPSLongitudeRef']) == 'W':
            longitude = -longitude

        return f"{latitude}, {longitude}"
    except Exception as e:
        return f"Erro ao extrair coordenadas GPS: {e}"

def get_pdf_metadata(file_path):
    doc = fitz.open(file_path)
    metadata = doc.metadata
    doc.close()  # Não esqueça de fechar o arquivo
    return metadata

# Função para selecionar arquivos
def select_file():
    """Abre uma janela para o usuário selecionar um arquivo"""
    root = Tk()
    root.withdraw()  # Esconde a janela principal do Tkinter
    file_path = filedialog.askopenfilename(
        title="Selecione um arquivo",
        filetypes=[("Arquivos PDF ou Imagem", "*.pdf;*.jpg;*.jpeg;*.png")]
    )
    return file_path


# Função principal de análise de arquivos
def analyze_file(file_path):
    """Identifica o tipo de arquivo e realiza a análise correspondente"""
    if file_path.lower().endswith(('.pdf')):
        metadata = get_pdf_metadata(file_path)
        return {'type': 'PDF', 'metadata': metadata}
    elif file_path.lower().endswith(('.jpg', '.jpeg', '.png')):
        metadata = get_image_metadata(file_path)
        return {'type': 'Imagem', 'metadata': metadata}
    else:
        return {'error': 'Tipo de arquivo não suportado.'}


# Menu principal
def main_menu():
    file_path = None
    while True:
        print(Fore.YELLOW +"\n--- Menu Principal ---\n\n")
        print(Fore.WHITE +"1. Selecionar novo arquivo\n")
        print(Fore.WHITE +"2. Exibir metadados\n")
        
        print(Fore.WHITE +"3. Editar metadados (somente PDFs)\n")
        print(Fore.WHITE +"4. Limpar metadados (somente PDFs)\n")
        print(Fore.WHITE +"5. Sair\n\n")
        choice = input("Escolha uma opção: ")

        if choice == '1':
            file_path = select_file()
            if file_path:
                print(Fore.GREEN +f"Arquivo selecionado: {file_path}")
            else:
                print(Fore.RED +"Nenhum arquivo foi selecionado.")
        elif choice == '2':
            if file_path:
                results = analyze_file(file_path)
                if 'error' in results:
                    print(results['error'])
                else:
                    print(f"\nTipo de Arquivo: {results['type']}")
                    print(Fore.YELLOW +"Metadados:")
                    for key, value in results['metadata'].items():
                        print(f"  {key}: {value}")
            else:
                print(Fore.RED +"Por favor, selecione um arquivo primeiro.")
        elif choice == '3':
            if file_path and file_path.lower().endswith('.pdf'):
                new_pdf = edit_pdf_metadata(file_path)
                print(Fore.GREEN +f"Metadados editados. Novo arquivo salvo em: {new_pdf}")
            elif file_path:
                print(Fore.RED +"A edição de metadados está disponível apenas para arquivos PDF.")
            else:
                print(Fore.RED +"Por favor, selecione um arquivo PDF primeiro.")
        elif choice == '4':
            if file_path and file_path.lower().endswith('.pdf'):
                cleaned_path = clean_pdf_metadata(file_path)
                print(Fore.GREEN +f"Metadados limpos. Novo arquivo salvo em: {cleaned_path}")
            elif file_path:
                print(Fore.RED +"A limpeza de metadados está disponível apenas para arquivos PDF.")
            else:
                print(Fore.RED +"Por favor, selecione um arquivo PDF primeiro.")
        elif choice == '5':
            print(Fore.RED +"Saindo do programa.")
            break
        else:
            print("Opção inválida. Tente novamente.")


# Função para limpar metadados de PDF
def clean_pdf_metadata(file_path):
    """Limpa os metadados de um PDF e salva em um novo arquivo"""
    new_file_path = file_path.replace('.pdf', '.pdf')
    with open(file_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        pdf_writer = PyPDF2.PdfWriter()

        # Copia as páginas do PDF original para o novo
        for page in pdf_reader.pages:
            pdf_writer.add_page(page)

        # Remove todos os metadados
        pdf_writer.add_metadata({})

        # Salva o novo PDF
        with open(new_file_path, 'wb') as new_file:
            pdf_writer.write(new_file)
    
    return new_file_path


# Execução do programa
if __name__ == '__main__':
    print(Fore.GREEN +"Bem-vindo ao Analisador de Metadados!")
    main_menu()