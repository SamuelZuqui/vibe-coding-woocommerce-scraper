import os
import glob
import csv
import re
import pandas as pd

INPUT_DIR = os.path.dirname(os.path.abspath(__file__))
ORIGINAL_CSV = os.path.join(INPUT_DIR, "catalogo_maquinas.csv")
OUTPUT_WOO_FILE = os.path.join(INPUT_DIR, "woocommerce_catalogo_maquinas.csv")


def eh_erro(val):
    if pd.isna(val):
        return True
    txt = str(val).strip()
    if not txt or txt.upper() == "N/A":
        return True
    if "⚠️" in txt or "[ERRO:" in txt or "[ERRO" in txt:
        return True
    return False


def desgrudar_texto_portugues(txt):
    if eh_erro(txt):
        return ""
    
    t = str(txt).strip()
    t = re.sub(r'</?p>', '', t)

    t = t.replace("LM-3628Gvem", "LM-3628G vem")
    t = t.replace("emmateriais", "em materiais")
    t = t.replace("jaquetase", "jaquetas e")
    t = t.replace("combraço", "com braço")
    t = t.replace("alcançandovelocidade", "alcançando velocidade")
    t = t.replace("aJKT9280D732PLQI18entrega", "a JKT9280D732PLQI18 entrega")
    t = t.replace("C5000-364/02chega", "C5000-364/02 chega")
    t = t.replace("econfortável", "e confortável")
    t = t.replace("não hánecessidade", "não há necessidade")
    t = t.replace("euma", "e uma")
    t = t.replace("comoSun", "como Sun")
    t = t.replace("buscaprecisão", "busca precisão")
    t = t.replace("superiorem", "superior em")

    t = re.sub(r'([a-zà-ú])(\.)([A-ZÀ-Ú])', r'\1. \3', t)
    t = re.sub(r'([a-zà-ú])(\,)([A-ZÀ-Úa-zà-ú])', r'\1, \3', t)
    t = re.sub(r'(^|\s|\.|\,)(O|A|Os|As)([A-ZÁÉÍÓÚÂÊÔÃÕ][a-záéíóúâêôãõç])', r'\1\2 \3', t)

    verbos = [
        "proporciona", "proporcionando", "garante", "garantindo", "oferece", "oferecendo",
        "apresenta", "apresentando", "permite", "permitindo", "desenvolvido", "desenvolvida",
        "projetado", "projetada", "ideal", "essencial", "possui", "traz", "elimina", "facilita",
        "auxilia", "assegura", "aumenta", "reduz", "é", "foi", "vem", "chega", "entrega"
    ]

    for v in verbos:
        pattern = r'([A-Za-z0-9ÁÉÍÓÚÂÊÔÃÕáéíóúâêôãõç\-]{2,})(' + re.escape(v) + r')(\s|\.|\,|<|\Z)'
        def replacer(match):
            palavra_base = match.group(1)
            verbo_match = match.group(2)
            resto = match.group(3)
            if verbo_match in ["é", "foi", "vem"]:
                if re.search(r'[A-Z0-9]$', palavra_base) or palavra_base.lower() in [
                    "costura", "uso", "ideal", "alta", "resistência", "industrial", 
                    "galoneira", "overlock", "reta", "qualidade", "durabilidade", "material"
                ]:
                    return f"{palavra_base} {verbo_match}{resto}"
                return match.group(0)
            else:
                return f"{palavra_base} {verbo_match}{resto}"

        t = re.sub(pattern, replacer, t)

    return t


def separar_e_formatar_descricao_maquina(texto_completo):
    if eh_erro(texto_completo):
        return "", ""

    txt = str(texto_completo).strip()
    txt = re.sub(r'</?p>', '', txt)

    pattern_corte = r'(APLICAÇÃO:|UTILIZAÇÃO:|FUNÇÕES PRINCIPAIS:|PRINCIPAIS FUNÇÕES:|DIFERENCIAIS TÉCNICOS:)'
    match = re.search(pattern_corte, txt, flags=re.IGNORECASE)

    if match:
        idx_corte = match.start()
        comercial_bruta = txt[:idx_corte].strip()
        tecnica_bruta = txt[idx_corte:].strip()
    else:
        comercial_bruta = txt
        tecnica_bruta = ""

    short_desc_clean = desgrudar_texto_portugues(comercial_bruta)
    paragrafos_comerciais = [p.strip() for p in short_desc_clean.split("\n\n") if p.strip()]
    res_short = [f"<p>{p}</p>" if not p.startswith("<p>") else p for p in paragrafos_comerciais]
    desc_curta_final = "".join(res_short)

    desc_tecnica_longa_html = formatar_bloco_tecnico_maquina(tecnica_bruta)

    return desc_curta_final, desc_tecnica_longa_html


def formatar_bloco_tecnico_maquina(tecnica_str):
    if not tecnica_str or eh_erro(tecnica_str):
        return ""

    t = str(tecnica_str).strip()
    t = t.replace("Tecidospesados", "Tecidos pesados")
    t = t.replace("Modelo do tampo:", " | Modelo do tampo: ")
    t = t.replace("UTILIZAÇÃO:", " | UTILIZAÇÃO: ")
    t = t.replace("APLICAÇÃO:", "APLICAÇÃO: ")
    t = t.replace("PRINCIPAIS FUNÇÕES:", "\n\nPRINCIPAIS FUNÇÕES:\n")
    t = t.replace("FUNÇÕES PRINCIPAIS:", "\n\nFUNÇÕES PRINCIPAIS:\n")
    t = t.replace("DIFERENCIAIS TÉCNICOS:", "\n\nDIFERENCIAIS TÉCNICOS:\n")

    sub_itens = [
        "Lubrificação Automática:", "Parada de Agulha:", "Regulagem de Velocidade:",
        "Altura do Calcador:", "Baixo Nível de Ruído:", "Luz de LED Embutida:",
        "Posicionador de Agulha:", "Corte de Linha Automático:", "Levantador de Calcador:",
        "Arremate Inicial e Final:", "Limpa Fio:"
    ]
    for sub in sub_itens:
        t = t.replace(sub, f"\n{sub} ")

    t = t.replace("✅", "\n✅ ")

    linhas = [l.strip() for l in t.split("\n") if l.strip()]
    blocos_html = []
    bloco_atual = []

    for l in linhas:
        if l.startswith("PRINCIPAIS FUNÇÕES:") or l.startswith("FUNÇÕES PRINCIPAIS:"):
            if bloco_atual:
                blocos_html.append("<p>" + "<br>".join(bloco_atual) + "</p>")
                bloco_atual = []
            blocos_html.append("<p><strong>Funções Principais:</strong></p>")
        elif l.startswith("DIFERENCIAIS TÉCNICOS:"):
            if bloco_atual:
                blocos_html.append("<p>" + "<br>".join(bloco_atual) + "</p>")
                bloco_atual = []
            blocos_html.append("<p><strong>Diferenciais Técnicos:</strong></p>")
        elif l.startswith("APLICAÇÃO:"):
            txt_app = l.replace("APLICAÇÃO:", "").strip()
            bloco_atual.append(f"<strong>Aplicação:</strong> {txt_app}")
        elif "UTILIZAÇÃO:" in l:
            partes = l.split("|")
            for p in partes:
                p_s = p.strip()
                if p_s.startswith("UTILIZAÇÃO:"):
                    bloco_atual.append(f"<strong>Utilização:</strong> {p_s.replace('UTILIZAÇÃO:', '').strip()}")
                elif p_s.startswith("Modelo do tampo:"):
                    bloco_atual.append(f"<strong>Modelo do Tampo:</strong> {p_s.replace('Modelo do tampo:', '').strip()}")
                elif p_s:
                    bloco_atual.append(p_s)
        else:
            for sub in sub_itens:
                if l.startswith(sub):
                    label = sub.replace(":", "")
                    conteudo = l[len(sub):].strip()
                    l = f"<strong>{label}:</strong> {conteudo}"
                    break
            bloco_atual.append(l)

    if bloco_atual:
        blocos_html.append("<p>" + "<br>".join(bloco_atual) + "</p>")

    return "\n\n".join(blocos_html)


def converter_catalogo_para_woocommerce():
    if not os.path.exists(ORIGINAL_CSV):
        print(f"[ERRO] Arquivo '{ORIGINAL_CSV}' não encontrado.")
        return

    print(f"[*] Carregando catálogo bruto: '{ORIGINAL_CSV}'...")
    df_orig = pd.read_csv(ORIGINAL_CSV, sep=";", encoding="utf-8-sig")

    df_woo = pd.DataFrame()

    df_woo["SKU"] = df_orig["sku"].apply(lambda val: str(val).strip() if not eh_erro(val) else "N/A")
    df_woo["Name"] = df_orig["nome"].fillna("N/A")
    df_woo["Categories"] = df_orig["categoria"].apply(lambda val: str(val).replace(" - ", " > ").strip() if not eh_erro(val) else "")
    
    def formatar_preco(val):
        if eh_erro(val): return ""
        txt = str(val).replace("R$", "").strip().replace(".", "").replace(",", ".")
        match = re.search(r'([\d\.]+)', txt)
        return f"{float(match.group(1)):.2f}" if match else ""

    df_woo["Regular price"] = df_orig["preco_a_vista"].apply(formatar_preco)

    # Separação Inteligente de Descrição Comercial (Curta) vs Descrição Longa Técnica
    short_descs = []
    long_descs = []

    for idx, row in df_orig.iterrows():
        desc_bruta = str(row.get("descricao", ""))
        curta_limpa, tecnica_maquina_html = separar_e_formatar_descricao_maquina(desc_bruta)
        short_descs.append(curta_limpa)

        blocos_longos = []
        voltagem_orig = row.get("voltagem", "")
        itens_orig = row.get("itens_inclusos", "")
        specs_orig = row.get("caracteristicas", "")

        if not eh_erro(voltagem_orig):
            blocos_longos.append(f"<p><strong>Voltagem:</strong> {str(voltagem_orig).strip()}</p>")

        if not eh_erro(itens_orig):
            itens_txt = str(itens_orig).replace("|", "<br>").replace(";", "<br>")
            blocos_longos.append(f"<p><strong>Itens Inclusos:</strong><br>{itens_txt}</p>")

        if not eh_erro(specs_orig):
            specs_txt = str(specs_orig).replace("|", "<br>").replace(";", "<br>")
            blocos_longos.append(f"<p><strong>Especificações Técnicas:</strong><br>{specs_txt}</p>")

        if tecnica_maquina_html:
            blocos_longos.append(tecnica_maquina_html)

        long_descs.append("\n\n".join(blocos_longos))

    df_woo["Short description"] = short_descs
    df_woo["Description"] = long_descs

    df_woo["Images"] = df_orig["fotos"].apply(lambda val: ", ".join([l.strip() for l in str(val).split("|")]) if not eh_erro(val) else "")

    df_woo["Attribute 1 name"] = "Marca"
    df_woo["Attribute 1 value(s)"] = df_orig["marca"].apply(lambda val: str(val).strip().upper() if not eh_erro(val) else "")
    df_woo["Attribute 1 visible"] = 1

    df_woo["Attribute 2 name"] = "Modelo"
    df_woo["Attribute 2 value(s)"] = df_orig["modelo"].apply(lambda val: str(val).strip().upper() if not eh_erro(val) else "")
    df_woo["Attribute 2 visible"] = 1

    df_woo["Attribute 3 name"] = "Voltagem"
    df_woo["Attribute 3 value(s)"] = df_orig["voltagem"].apply(lambda val: str(val).strip().upper() if not eh_erro(val) else "")
    df_woo["Attribute 3 visible"] = 1

    df_woo.to_csv(OUTPUT_WOO_FILE, index=False, sep=",", encoding="utf-8-sig", quoting=csv.QUOTE_MINIMAL)
    print(f"\n[SUCESSO] Catálogo exportado para WooCommerce em '{OUTPUT_WOO_FILE}' ({len(df_woo)} produtos)!")


if __name__ == "__main__":
    converter_catalogo_para_woocommerce()
