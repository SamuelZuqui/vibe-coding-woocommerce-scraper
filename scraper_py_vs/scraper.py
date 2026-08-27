import csv
import json
import os
import re
import time
import hashlib
from urllib.parse import urljoin, urlparse
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Tenta importar openpyxl para gerar planilhas Excel formatadas com cores
try:
    import openpyxl
    from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
    HAS_OPENPYXL = True
except ImportError:
    HAS_OPENPYXL = False

# ==============================================================================
# CONFIGURAÇÕES DO SCRAPER - EXECUÇÃO OFICIAL COMPLETA
# ==============================================================================
BASE_URL = "https://www.nathallymaquinas.com.br"
OUTPUT_CSV = "catalogo_maquinas.csv"
OUTPUT_WOO_CSV = "woocommerce_catalogo_maquinas.csv"

# Modo de teste: False para mapear TODOS os produtos de todas as categorias do site
TEST_MODE = False
MAX_TEST_PRODUCTS = 100000

# Delay em segundos entre a extração de um produto e outro
DELAY_ENTRE_PRODUTOS = 10

# Categorias conhecidas para mapeamento completo
CATEGORIAS_INICIAIS = [
    "https://www.nathallymaquinas.com.br/costura-industrial",
    "https://www.nathallymaquinas.com.br/costura-domestica",
    "https://www.nathallymaquinas.com.br/corte-e-passadoria",
    "https://www.nathallymaquinas.com.br/pecas-e-acessorios",
    "https://www.nathallymaquinas.com.br/prensa-termica"
]

MARCAS_CONHECIDAS = [
    "SUN SPECIAL", "SUNSPECIAL", "SUN-SPECIAL", "JACK", "LANMAX", "SINGER", 
    "YAMATA", "BRACOB", "ZOJE", "SIRUBA", "ELGIN", "MAQI", "KANSAL", "FOX", 
    "SANSEI", "WESTPRESS", "NATHALLY", "ANDREONI", "SEWMQ", "ALPHA", "NAGANO", "KRAUSE"
]

# Definição de campos críticos
CAMPOS_CRITICOS = {
    "sku": "SKU / Código Ausente",
    "nome": "Nome do Produto Ausente",
    "categoria": "Categoria Ausente",
    "marca": "Marca não Identificada",
    "modelo": "Modelo não Identificado",
    "voltagem": "Voltagem não Identificada",
    "preco_a_vista": "Preço À Vista Ausente",
    "descricao": "Descrição Ausente",
    "fotos": "Sem Fotos na Galeria",
    "caracteristicas": "Sem Especificações/Características"
}

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8",
    "Accept-Language": "pt-BR,pt;q=0.9,en-US;q=0.8,en;q=0.7",
}

session = requests.Session()
session.headers.update(HEADERS)


def fetch_page(url, retries=3):
    for attempt in range(retries):
        try:
            response = session.get(url, timeout=15)
            if response.status_code == 200:
                return BeautifulSoup(response.content, "html.parser")
        except Exception as e:
            print(f"[AVISO] Erro ao acessar {url} (Tentativa {attempt+1}/{retries}): {e}")
            time.sleep(1.5)
    return None


def formatar_sku(val):
    if pd.isna(val) or not str(val).strip() or str(val).strip() == "N/A":
        return "N/A"
    val_str = str(val).strip().replace(',', '.')
    if 'e+' in val_str.lower():
        try:
            return f"{int(float(val_str))}"
        except ValueError:
            pass
    val_clean = re.sub(r'[^0-9A-Za-z\-]', '', val_str)
    return val_clean if val_clean else "N/A"


def formatar_preco(val):
    if pd.isna(val) or not str(val).strip() or str(val).strip() == "N/A":
        return ""
    txt = str(val).replace("R$", "").strip()
    if "." in txt and "," in txt:
        txt = txt.replace(".", "").replace(",", ".")
    elif "," in txt:
        txt = txt.replace(",", ".")
    match = re.search(r'([\d\.]+)', txt)
    if match:
        try:
            return f"{float(match.group(1)):.2f}"
        except ValueError:
            return txt
    return ""


def formatar_categorias(val):
    if pd.isna(val) or not str(val).strip() or str(val).strip() == "N/A":
        return ""
    return str(val).replace(" - ", " > ").strip()


def formatar_imagens(val):
    if pd.isna(val) or not str(val).strip() or str(val).strip() == "N/A":
        return ""
    links = [link.strip() for link in str(val).split("|") if link.strip()]
    return ", ".join(links)


def formatar_especificacoes_brutas(texto_spec):
    if pd.isna(texto_spec) or not str(texto_spec).strip() or str(texto_spec).strip() == "N/A":
        return ""
    txt = str(texto_spec).strip()
    chaves = [
        "Frequência:", "Tipo de Agulha:", "Número de Agulhas:", "Número de Fios:",
        "Tipo de Lubrificação:", "Tipo de Motor:", "Velocidade do Motor (RPM):",
        "Velocidade do Motor:", "Voltagem:", "Potência (W):", "Potência:",
        "Tipo de material:", "Bitola:", "Dimensões:", "Peso:"
    ]
    for chave in chaves:
        pattern = r'([^\s>])(' + re.escape(chave) + r')'
        txt = re.sub(pattern, r'\1<br>\2', txt)
    txt = txt.replace(";", "<br>").replace("|", "<br>")
    linhas = [l.strip() for l in txt.split("<br>") if l.strip()]
    return "<br>".join(linhas)


def formatar_itens_inclusos_brutos(texto_itens):
    if pd.isna(texto_itens) or not str(texto_itens).strip() or str(texto_itens).strip() == "N/A":
        return ""
    txt = str(texto_itens).strip()
    txt = txt.replace("|", "<br>").replace(";", "<br>")
    txt = re.sub(r'([a-zA-ZáéíóúâêôãõçÁÉÍÓÚÂÊÔÃÕÇ\-\)\.\,])(\d+\s+[A-ZÁÉÍÓÚ])', r'\1<br>\2', txt)
    linhas = [l.strip() for l in txt.split("<br>") if l.strip()]
    return "<br>".join(linhas)


def formatar_descricao_curta_perfeita(caracteristicas, itens_inclusos):
    blocos = []
    specs_limpas = formatar_especificacoes_brutas(caracteristicas)
    if specs_limpas:
        blocos.append(f"<p><strong>Especificações:</strong><br>{specs_limpas}</p>")
    itens_limpos = formatar_itens_inclusos_brutos(itens_inclusos)
    if itens_limpos:
        blocos.append(f"<p><strong>Itens Inclusos:</strong><br>{itens_limpos}</p>")
    return "\n\n".join(blocos)


def limpar_e_formatar_descricao_completa(html_desc):
    if pd.isna(html_desc) or not str(html_desc).strip() or str(html_desc).strip() == "N/A":
        return ""
    txt = str(html_desc).strip()
    txt = re.sub(r'</?p>', '', txt)

    txt = txt.replace("AMáquina", "A Máquina")
    txt = txt.replace("não hánecessidade", "não há necessidade")
    txt = txt.replace("euma", "e uma")
    txt = txt.replace("=AGaloneira", "A Galoneira")
    txt = txt.replace("= AGaloneira", "A Galoneira")
    txt = txt.replace("SS5500Dapresenta", "SS5500D apresenta")
    txt = txt.replace("-SS5500Doferece", "- SS5500D oferece")

    txt = re.sub(r'(\d+%\.)([A-Z])', r'\1\n\n\2', txt)
    txt = re.sub(r'(convencionais\.)([A-Z])', r'\1\n\n\2', txt)

    txt = re.sub(r'(BASE:)\s*', r'\n\n<p><strong>BASE:</strong><br>', txt)
    txt = re.sub(r'(APLICAÇÃO:)\s*', r'</p>\n\n<p><strong>APLICAÇÃO:</strong><br>', txt)
    txt = re.sub(r'(UTILIZAÇÃO:)\s*', r'</p>\n\n<p><strong>UTILIZAÇÃO:</strong><br>', txt)
    txt = re.sub(r'(FUNÇÕES PRINCIPAIS:)\s*', r'</p>\n\n<p><strong>FUNÇÕES PRINCIPAIS:</strong></p>\n\n', txt)

    txt = re.sub(r'(Parada de Agulha:)\s*', r'<p><strong>Parada de Agulha:</strong><br>', txt)
    txt = re.sub(r'(Regulagem de Velocidade:)\s*', r'</p>\n\n<p><strong>Regulagem de Velocidade:</strong><br>', txt)
    txt = re.sub(r'(Luz de LED com \d+ Estágios:)\s*', r'</p>\n\n<p><strong>\g<1></strong><br>', txt)

    paragrafos = [p.strip() for p in txt.split("\n\n") if p.strip()]
    resultado = []
    for p in paragrafos:
        if not p.startswith("<p>"):
            p_formatted = f"<p>{p}</p>"
        else:
            p_formatted = p if p.endswith("</p>") else f"{p}</p>"
        resultado.append(p_formatted)

    return "\n\n".join(resultado)
