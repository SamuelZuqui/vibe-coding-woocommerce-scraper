import os
import glob
import math
import csv
import pandas as pd

INPUT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMPORT_DIR = os.path.join(INPUT_DIR, "importar_wordpress")
LOTES_DIR = os.path.join(IMPORT_DIR, "lotes_50_produtos")
ORIGINAL_CSV = os.path.join(INPUT_DIR, "catalogo_maquinas.csv")

os.makedirs(LOTES_DIR, exist_ok=True)


def carregar_master():
    master_file = os.path.join(IMPORT_DIR, "TODOS_OS_PRODUTOS_WOOCOMMERCE_COMPLETO.csv")
    if os.path.exists(master_file):
        return pd.read_csv(master_file, sep=",", encoding="utf-8-sig")
    return pd.DataFrame()


def dividir_em_lotes():
    df_master = carregar_master()
    if len(df_master) == 0:
        print("[ERRO] Arquivo master de produtos não encontrado.")
        return

    tam_lote = 50
    total = len(df_master)
    num_lotes = math.ceil(total / tam_lote)

    print(f"[*] Dividindo {total} produtos em {num_lotes} arquivos de 50 produtos...")

    for i in range(num_lotes):
        inicio = i * tam_lote
        fim = min((i + 1) * tam_lote, total)
        df_lote = df_master.iloc[inicio:fim]

        num_str = f"{i+1:02d}"
        nome = f"lote_{num_str}_produtos_{inicio+1:04d}_a_{fim:04d}.csv"
        caminho = os.path.join(LOTES_DIR, nome)

        df_lote.to_csv(caminho, index=False, sep=",", encoding="utf-8-sig", quoting=csv.QUOTE_MINIMAL)
        print(f"[Lote {num_str}/{num_lotes:02d}] Gerado '{nome}' ({len(df_lote)} produtos)")

    print("\n[SUCESSO] Lotes gerados na pasta 'importar_wordpress/lotes_50_produtos'!")


if __name__ == "__main__":
    dividir_em_lotes()
