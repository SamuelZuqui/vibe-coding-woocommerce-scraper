import os
import glob
import pandas as pd

INPUT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOTES_DIR = os.path.join(INPUT_DIR, "importar_wordpress", "lotes_50_produtos")
OUTPUT_FILE = os.path.join(INPUT_DIR, "importar_wordpress", "TODOS_OS_PRODUTOS_WOOCOMMERCE_COMPLETO.csv")


def unificar_lotes():
    files = sorted(glob.glob(os.path.join(LOTES_DIR, "*.csv")))
    if not files:
        print(f"[ERRO] Nenhum arquivo encontrado em '{LOTES_DIR}'.")
        return

    print(f"[*] Unificando {len(files)} lotes em um único arquivo master...")
    dfs = [pd.read_csv(f, sep=",", encoding="utf-8-sig") for f in files]
    df_master = pd.concat(dfs, ignore_index=True)

    df_master.to_csv(OUTPUT_FILE, index=False, sep=",", encoding="utf-8-sig")
    print(f"[SUCESSO] Gerado '{OUTPUT_FILE}' com {len(df_master)} produtos!")


if __name__ == "__main__":
    unificar_lotes()
