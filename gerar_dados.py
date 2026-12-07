# Gera vendas simuladas (CSV) para o experimento de Big Data
import sys, numpy as np, pandas as pd

def gerar(n, caminho, seed=42, bloco=1_000_000):
    rng = np.random.default_rng(seed)
    cats = np.array(["Eletronicos","Moda","Casa","Livros","Esportes","Beleza","Alimentos","Brinquedos"])
    ufs = np.array(["SP","MG","RJ","RS","PR","BA","SC","GO","PE","CE"])
    pags = np.array(["cartao","pix","boleto"])
    primeiro, feitos = True, 0
    while feitos < n:
        m = min(bloco, n - feitos)
        df = pd.DataFrame({
            "id": np.arange(feitos, feitos + m),
            "data": pd.to_datetime("2025-01-01") + pd.to_timedelta(rng.integers(0, 365*24*3600, m), unit="s"),
            "categoria": rng.choice(cats, m, p=[.2,.18,.15,.1,.1,.1,.1,.07]),
            "uf": rng.choice(ufs, m),
            "pagamento": rng.choice(pags, m, p=[.5,.4,.1]),
            "quantidade": rng.integers(1, 6, m),
            "valor": np.round(rng.lognormal(4.0, 0.8, m), 2),
        })
        df.to_csv(caminho, mode="w" if primeiro else "a", header=primeiro, index=False)
        primeiro = False
        feitos += m

if __name__ == "__main__":
    gerar(int(sys.argv[1]), sys.argv[2])