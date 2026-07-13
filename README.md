# 📄 PDF Metadata Manager

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python&logoColor=white)
![PyPDF2](https://img.shields.io/badge/PyPDF2-3.x-orange?style=for-the-badge)
![PyMuPDF](https://img.shields.io/badge/PyMuPDF-1.x-red?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

**Ferramenta poderosa para visualizar, editar e limpar metadados de arquivos PDF e imagens via terminal interativo.**

</div>

---

## 📋 Sobre o Projeto

O **PDF Metadata Manager** é uma ferramenta em Python desenvolvida para quem precisa ter controle total sobre as informações ocultas (metadados) presentes em arquivos PDF e imagens. Seja para proteger sua privacidade, limpar rastros de autoria, ou simplesmente atualizar informações incorretas — esta ferramenta resolve com poucos cliques.

### 🔍 O que são metadados?

Metadados são informações embutidas nos arquivos que não aparecem no conteúdo visível, mas que revelam dados como:
- **Quem criou** o documento (autor)
- **Quando foi criado** e **modificado**
- **Qual software** foi usado para criá-lo
- **Localização GPS** (no caso de imagens)
- Palavras-chave, assunto, produtor e muito mais

---

## ✨ Funcionalidades

| Funcionalidade | Descrição |
|---|---|
| 📂 **Seleção de Arquivo** | Interface gráfica (Tkinter) para selecionar PDF ou imagem |
| 🔎 **Visualizar Metadados** | Exibe todos os metadados do arquivo selecionado |
| ✏️ **Editar Metadados (PDF)** | Permite alterar campos como autor, título, assunto, palavras-chave, etc. |
| 🧹 **Limpar Metadados (PDF)** | Remove completamente todos os metadados do PDF |
| 📸 **Suporte a Imagens** | Lê metadados EXIF de imagens (JPG, JPEG, PNG), incluindo dados GPS |
| 🎨 **Interface Colorida** | Terminal com saída colorida e organizada via Colorama |
| 📝 **Anotações de PDF** | Extrai e exibe anotações/modificações feitas no documento |

---

## 🚀 Instalação

### Pré-requisitos

- Python 3.8 ou superior
- pip (gerenciador de pacotes Python)

### Clone o repositório

```bash
git clone https://github.com/matheusfrsneves/pdf-metadata-manager.git
cd pdf-metadata-manager
```

### Instale as dependências

```bash
pip install PyPDF2 PyMuPDF pdfminer.six Pillow exifread colorama
```

Ou, se houver um `requirements.txt`:

```bash
pip install -r requirements.txt
```

---

## 📦 Dependências

| Biblioteca | Versão | Uso |
|---|---|---|
| `PyPDF2` | ≥ 3.0 | Leitura e escrita de metadados PDF |
| `PyMuPDF` (fitz) | ≥ 1.18 | Extração avançada de conteúdo PDF |
| `pdfminer.six` | ≥ 20221105 | Extração de texto de PDFs |
| `Pillow` | ≥ 9.0 | Leitura de imagens e dados EXIF |
| `exifread` | ≥ 3.0 | Leitura detalhada de metadados EXIF |
| `colorama` | ≥ 0.4 | Interface de terminal colorida |
| `tkinter` | Built-in | Janelas de seleção de arquivo e diálogo |

---

## ▶️ Como Usar

Execute o script principal:

```bash
python pdf.py
```

Você verá o **Menu Principal** interativo no terminal:

```
--- Menu Principal ---

1. Selecionar novo arquivo
2. Exibir metadados
3. Editar metadados (somente PDFs)
4. Limpar metadados (somente PDFs)
5. Sair
```

### Passo a Passo

1. **Opção 1** → Abre uma janela gráfica para você selecionar o arquivo PDF ou imagem desejado.
2. **Opção 2** → Exibe no terminal todos os metadados encontrados no arquivo.
3. **Opção 3** → Abre diálogos para você inserir novos valores para cada campo de metadado do PDF.
4. **Opção 4** → Remove todos os metadados do PDF, salvando uma versão limpa.
5. **Opção 5** → Encerra o programa.

---

## 🗂️ Campos de Metadados Suportados (PDF)

| Campo | Descrição |
|---|---|
| `Author` | Nome do autor do documento |
| `Title` | Título do documento |
| `Subject` | Assunto/tema do documento |
| `Keywords` | Palavras-chave associadas |
| `Producer` | Software que gerou o PDF |
| `Creator` | Aplicativo que criou o documento |
| `CreationDate` | Data de criação |
| `ModDate` | Data da última modificação |
| `Trapped` | Indica se o documento tem "trapping" |

---

## 📷 Suporte a Imagens (EXIF)

Para imagens **JPG/JPEG/PNG**, o sistema extrai:

- Formato e tamanho da imagem
- Modo de cor (RGB, CMYK, etc.)
- Todos os campos EXIF disponíveis
- **Coordenadas GPS** (latitude e longitude convertidas para decimal)
- Data e hora de captura, câmera utilizada, e muito mais

---

## 📁 Estrutura do Projeto

```
pdf-metadata-manager/
│
├── pdf.py              # Script principal com toda a lógica
├── README.md           # Documentação do projeto
└── requirements.txt    # Dependências do projeto (opcional)
```

---

## 🛡️ Casos de Uso

- 🔒 **Privacidade**: Remova metadados antes de compartilhar documentos confidenciais
- 📄 **Correção de documentos**: Atualize informações incorretas de autor ou data
- 🕵️ **Investigação forense**: Analise metadados de arquivos para fins de auditoria
- 🖼️ **Análise de imagens**: Verifique onde e quando uma foto foi tirada via GPS EXIF

---

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:

1. Fazer um **fork** do projeto
2. Criar uma **branch** para sua feature (`git checkout -b feature/nova-funcionalidade`)
3. Fazer o **commit** das mudanças (`git commit -m 'feat: adiciona nova funcionalidade'`)
4. Fazer o **push** para a branch (`git push origin feature/nova-funcionalidade`)
5. Abrir um **Pull Request**

---

## 👤 Autor

**Matheus Neves**

- GitHub: [@matheusfrsneves](https://github.com/matheusfrsneves)
- Email: matheusfrsneves2021@gmail.com

---

## 📄 Licença

Este projeto está sob a licença **MIT**. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

<div align="center">
  Feito com ❤️ por Matheus Neves
</div>
