import os
import pandas as pd

INPUT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_MASTER = os.path.join(INPUT_DIR, "importar_wordpress", "TODOS_OS_PRODUTOS_WOOCOMMERCE_COMPLETO.csv")


def checar_duplicados():
    if not os.path.exists(CSV_MASTER):
        print(f"[ERRO] Arquivo não encontrado: {CSV_MASTER}")
        return

    df = pd.read_csv(CSV_MASTER, sep=",", encoding="utf-8-sig")
    skus = df["SKU"].astype(str).str.strip()

    contagem = skus.value_counts()
    duplicados = contagem[contagem > 1]

    print("==================================================================")
    print("                AUDITORIA DE SKUs DUPLICADOS                      ")
    print("==================================================================")
    print(f"Total de produtos no CSV: {len(df)}")
    print(f"Total de SKUs únicos: {skus.nunique()}")
    print(f"Total de SKUs repetidos: {len(duplicados)}")

    if len(duplicados) > 0:
        print("\nExemplo de SKUs que aparecem mais de uma vez:")
        for sku_val, qtd in duplicados.head(10).items():
            print(f"- SKU '{sku_val}' ({qtd} ocorrências)")
    else:
        print("\n✅ NENHUM SKU DUPLICADO ENCONTRADO NO ARQUIVO!")
    print("==================================================================")


if __name__ == "__main__":
    checar_duplicados()
