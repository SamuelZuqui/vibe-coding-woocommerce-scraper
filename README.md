# 🛒 Python WooCommerce Catalog Migrator

> 🇧🇷 Português | 🇺🇸 English

Pipeline em Python para extração, tratamento e migração de catálogos de e-commerce para o formato de importação do WooCommerce.

O projeto foi desenvolvido para automatizar a migração de um catálogo real com **mais de 1.200 produtos**, substituindo um processo que exigiria grande quantidade de trabalho manual.

---

## 🇧🇷 Português

### 📌 Sobre o projeto

O objetivo deste projeto foi automatizar a migração de produtos entre dois e-commerces.

A origem continha mais de **1.200 produtos**, distribuídos entre diferentes categorias, subcategorias e páginas, com informações que precisavam ser tratadas antes da importação no WooCommerce.

Para resolver o problema, desenvolvi um pipeline em **Python** responsável por:

- percorrer o catálogo automaticamente;
- extrair informações dos produtos;
- tratar e normalizar os dados;
- estruturar categorias e atributos;
- gerar arquivos CSV compatíveis com WooCommerce.

---

## 🔄 Pipeline

O fluxo principal do projeto é:

```text
E-commerce de origem
        ↓
Web Scraping
        ↓
Extração dos produtos
        ↓
Limpeza e normalização
        ↓
Estruturação para WooCommerce
        ↓
Geração dos arquivos CSV
        ↓
Importação no WooCommerce
```

---

## 🧩 Principais desafios

Durante o desenvolvimento, alguns dos problemas encontrados foram:

- navegação entre categorias e subcategorias;
- paginação automática do catálogo;
- HTML inconsistente;
- palavras concatenadas nas descrições;
- preços no formato brasileiro;
- SKUs em formatos inconsistentes;
- atributos misturados ao texto das descrições;
- organização das imagens dos produtos;
- preparação dos dados para importação no WooCommerce.

---

## ⚙️ Funcionalidades

### 🕷️ Extração do catálogo

O scraper percorre categorias, subcategorias e páginas automaticamente para localizar e processar os produtos.

### 💰 Normalização de preços

Conversão do formato brasileiro:

```text
R$ 5.031,00
```

para:

```text
5031.00
```

formato utilizado na importação.

### 🏷️ Tratamento de SKUs

Normalização dos códigos dos produtos, incluindo casos em que os dados foram interpretados em notação científica.

Exemplo:

```text
2.02E+12
```

é convertido para uma string numérica adequada.

### 🧹 Limpeza de HTML

Tratamento das descrições extraídas para remover inconsistências e melhorar a estrutura do conteúdo antes da importação.

### 📂 Estruturação de categorias

Conversão da hierarquia do catálogo para o padrão utilizado pelo WooCommerce:

```text
Categoria > Subcategoria
```

### 🏷️ Atributos do WooCommerce

Organização de informações como:

- Marca
- Modelo
- Voltagem

no formato esperado pelo importador nativo do WooCommerce.

### 🖼️ Imagens

Organização das URLs das imagens de cada produto para inclusão no arquivo CSV.

### 📦 Geração de lotes

O catálogo também pode ser dividido automaticamente em arquivos de **50 produtos**, facilitando importações graduais e reduzindo o risco de problemas em hospedagens com recursos limitados.

---

## 📊 Resultado

O processo transformou a migração de **mais de 1.200 produtos** em um fluxo automatizado e reutilizável.

Em vez de cadastrar e ajustar manualmente cada produto, o pipeline realiza:

```text
Extração → Tratamento → Normalização → CSV → WooCommerce
```

Isso reduz trabalho repetitivo e mantém uma estrutura consistente entre os produtos importados.

---

## 📂 Estrutura do projeto

```text
scraper_py_vs/
├── scraper.py
├── converter_woocommerce.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── utils/
    ├── gerar_lotes_50_produtos.py
    ├── checar_duplicados.py
    └── unificar_lotes.py
```

### Arquivos principais

**`scraper.py`**

Responsável pela navegação e extração dos dados do catálogo.

**`converter_woocommerce.py`**

Realiza o tratamento dos dados e converte o catálogo para a estrutura esperada pelo WooCommerce.

**`utils/gerar_lotes_50_produtos.py`**

Divide o catálogo em arquivos menores para importação.

**`utils/checar_duplicados.py`**

Verifica possíveis SKUs duplicados.

**`utils/unificar_lotes.py`**

Permite unificar arquivos CSV processados.

---

## 🚀 Como executar

### 1. Clone o repositório

```bash
git clone https://github.com/SamuelZuqui/python-woocommerce-catalog-migrator.git
```

Entre na pasta:

```bash
cd python-woocommerce-catalog-migrator
```

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Execute o scraper

```bash
python scraper.py
```

### 4. Converta os dados para WooCommerce

```bash
python converter_woocommerce.py
```

### 5. Gere lotes de 50 produtos

Opcionalmente:

```bash
python utils/gerar_lotes_50_produtos.py
```

---

## 🛠️ Tecnologias

- Python
- Requests
- BeautifulSoup
- Pandas
- Regex
- CSV
- HTML
- WooCommerce
- WordPress

---

## 🤖 Uso de IA no desenvolvimento

Ferramentas de IA foram utilizadas como apoio durante algumas etapas do desenvolvimento e refinamento do projeto.

A implementação foi acompanhada por testes, ajustes e validações utilizando os dados reais do catálogo, principalmente nos processos de extração, normalização e preparação dos arquivos para WooCommerce.

---

# 🇺🇸 English

## 📌 Project Overview

This project is a **Python-based pipeline for extracting, cleaning, transforming and migrating e-commerce product catalogs to WooCommerce**.

It was developed to automate the migration of a real catalog containing **more than 1,200 products** distributed across multiple categories, subcategories and pages.

The pipeline handles the complete process:

```text
Source E-commerce
       ↓
Web Scraping
       ↓
Product Extraction
       ↓
Data Cleaning
       ↓
Data Normalization
       ↓
WooCommerce CSV
       ↓
Import
```

---

## ⚙️ Features

- Automatic category and subcategory crawling
- Pagination handling
- Product data extraction
- HTML cleaning and normalization
- Brazilian currency conversion
- SKU normalization
- WooCommerce category hierarchy generation
- Product attribute extraction
- Product image organization
- Short and long description processing
- WooCommerce-compatible CSV generation
- Automatic CSV batch splitting

---

## 💰 Price normalization

Example:

```text
R$ 5.031,00
```

becomes:

```text
5031.00
```

---

## 🏷️ Product attributes

The pipeline structures attributes such as:

- Brand
- Model
- Voltage

using WooCommerce's native product attribute format.

---

## 📦 Batch processing

Large catalogs can automatically be split into CSV files containing **50 products each**, making imports easier to manage on environments with limited server resources.

---

## 📊 Result

More than **1,200 products** can be processed through an automated pipeline instead of being manually migrated and formatted.

```text
Scraping → Cleaning → Normalization → CSV → WooCommerce
```

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/SamuelZuqui/python-woocommerce-catalog-migrator.git
```

Enter the project directory:

```bash
cd python-woocommerce-catalog-migrator
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the scraper:

```bash
python scraper.py
```

Convert the catalog:

```bash
python converter_woocommerce.py
```

---

## 🛠️ Tech Stack

- Python
- Requests
- BeautifulSoup
- Pandas
- Regex
- CSV
- HTML
- WooCommerce
- WordPress

---

## 🤖 AI-assisted development

AI tools were used as supporting tools during selected development and refinement stages.

The pipeline was tested, adjusted and validated against real catalog data throughout the implementation process.

---

## 📄 License

Distributed under the MIT License.
