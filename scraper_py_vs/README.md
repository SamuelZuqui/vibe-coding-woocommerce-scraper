# 🛒 Vibe Coding Web Scraper & WooCommerce Data Pipeline

> **[🇧🇷 Português](#-português) | [🇺🇸 English](#-english)**

---

## 🇧🇷 Português

### 📌 Visão Geral do Projeto
Este projeto foi desenvolvido utilizando a metodologia de **Vibe Coding** (desenvolvimento assistido por IA generativa e agentes inteligentes com refinos manuais de arquitetura). O objetivo principal foi resolver uma dor real de e-commerce: migrar e estruturar automaticamente um catálogo complexo de **mais de 1.200 produtos industriais** (máquinas de costura, equipamentos especiais, peças de reposição e acessórios) direto para o padrão nativo de importação do **WooCommerce / WordPress**.

### 💡 A Dor do Cliente & A Solução
- **O Problema**: A loja original continha dados desalinhados, descrições HTML com palavras coladas (ex: `LM-3628Gvem`, `Grandeproporciona`), preços formatados no padrão brasileiro (`R$ 5.031,00`), notações científicas em SKUs (`2,02E+12`) e atributos de máquinas misturados dentro do texto comercial. Fazer essa migração manualmente levaria semanas de trabalho repetitivo.
- **A Solução**: Um pipeline em Python que automatiza a raspagem por subcategorias e paginação, aplica higienização gramatical avançada, separa descrições curtas e longas, extrai atributos nativos (Marca, Modelo, Voltagem) e formata arquivos CSV prontos para importação em lote com 1 clique no WooCommerce.

### 🌟 Principais Funcionalidades
- 🕷️ **Raspagem Completa de Catálogo**: Mapeamento inteligente de subcategorias com paginação automática.
- 🧠 **Motor de Desgrudamento Gramatical**: Regras regex avançadas para separar artigos, marcas, modelos e verbos grudados no HTML original.
- 🎯 **Tratamento de Dados de Alta Precisão**:
  - **SKU**: Conversão de notação científica para strings numéricas limpas.
  - **Preços**: Conversão de moeda BRL (`R$ 5.031,00`) para decimal internacional (`5031.00`).
  - **Hierarquia de Categorias**: Formatação com o separador nativo do WooCommerce (`Categoria > Subcategoria`).
  - **Galeria de Imagens**: Fusão das imagens do produto em lista separada por vírgula.
- ✂️ **Separação Inteligente de Descrições**:
  - **Descrição Curta**: Apenas o texto comercial introdutório limpo.
  - **Descrição Longa**: Organização em tópicos HTML com `<p>` e `<br>` de Voltagem, Itens Inclusos, Especificações Técnicas, Aplicação, Utilização, Funções Principais e Diferenciais Técnicos.
- 🏷️ **Atributos Nativos WooCommerce**: Formatação das tríades de Marca, Modelo e Voltagem (`Attribute N name`, `Attribute N value(s)`, `Attribute N visible`).
- 📦 **Fatiador de Lotes (50 Produtos por Arquivo)**: Utilitário para fatiar o catálogo em arquivos de 50 produtos para envios seguros sem sobrecarregar a hospedagem.

---

### 📂 Estrutura do Repositório

```text
scraper_py_vs/
├── scraper.py                 # Script principal de extração e mapeamento do catálogo
├── converter_woocommerce.py   # Pipeline de conversão oficial para o padrão WooCommerce
├── requirements.txt           # Dependências do projeto (requests, beautifulsoup4, pandas...)
├── README.md                  # Documentação bilíngue do projeto
├── .gitignore                 # Filtros de arquivos temporários e caches
└── utils/                     # Utilitários auxiliares de dados
    ├── gerar_lotes_50_produtos.py  # Fatiador em lotes de 50 produtos
    ├── checar_duplicados.py        # Auditoria de SKUs duplicados
    └── unificar_lotes.py           # Unificador de arquivos CSV
```

---

### 🚀 Como Executar

#### 1. Instalar Dependências
```bash
pip install -r requirements.txt
```

#### 2. Executar o Scraper Principal
```bash
python scraper.py
```

#### 3. Converter Catálogo para WooCommerce
```bash
python converter_woocommerce.py
```

#### 4. Gerar Lotes de 50 Produtos (Opcional)
```bash
python utils/gerar_lotes_50_produtos.py
```

---

## 🇺🇸 English

### 📌 Project Overview
This project was built using **Vibe Coding** methodology (AI-assisted software engineering paired with targeted manual architecture refinements). Its main goal was to solve a real-world e-commerce pain point: automatically scraping, structuring, and migrating a complex industrial catalog of **over 1,200 products** directly into **WooCommerce / WordPress native CSV import format**.

### 💡 Client Pain Point & The Solution
- **The Problem**: The original store contained messy HTML descriptions with concatenated words (e.g., `LM-3628Gvem`, `Grandeproporciona`), Brazilian BRL currency formatting (`R$ 5.031,00`), scientific notation in SKUs (`2.02E+12`), and technical machine specs mixed into commercial text. Manual migration would take weeks of tedious work.
- **The Solution**: An automated Python pipeline that crawls subcategories with pagination, applies text ungluing, splits short vs long descriptions, extracts native attributes (Brand, Model, Voltage), and outputs CSV files ready for 1-click WooCommerce batch import.

### 🌟 Key Features
- 🕷️ **Full Catalog Scraping**: Crawls multi-level subcategory trees with automatic pagination.
- 🧠 **Grammatical Text Ungluer**: Regex rules to separate articles, brands, model numbers, and verbs concatenated during scraping.
- 🎯 **High-Precision Normalization**:
  - **SKUs**: Converts scientific notation into clean numeric string codes.
  - **Prices**: Formats BRL currency (`R$ 5.031,00`) to international decimal dot (`5031.00`).
  - **Categories**: Converts category paths into WooCommerce format (`Category > Subcategory`).
  - **Images**: Merges image URLs separated by commas.
- ✂️ **Smart Description Splitter**:
  - **Short Description**: Clean commercial introduction text.
  - **Long Description**: Structured HTML with Voltage, Included Items, Technical Specs, Application, Usage, Main Features, and Technical Differentials.
- 🏷️ **Native WooCommerce Attributes**: 3-column triads for Brand, Model, and Voltage.
- 📦 **50-Item Batch Exporter**: Utility to split large catalogs into 50-item CSV files for safe WooCommerce uploads.

---

### 🤝 License
Distributed under the MIT License.
