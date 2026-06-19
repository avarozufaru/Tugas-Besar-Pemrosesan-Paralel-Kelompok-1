import pandas as pd

# Load dataset asli
df = pd.read_csv("spam.csv", encoding='latin-1')

# Ambil hanya kolom penting
df = df[['v1', 'v2']]

# Target jumlah data
targets = [10000, 25000, 50000, 75000, 100000]

for target in targets:
    # Sampling dengan replacement secara vektorized (cepat untuk target besar)
    new_df = df.sample(n=target, replace=True, random_state=42).reset_index(drop=True)

    filename = f"spam_{target}.csv"
    new_df.to_csv(filename, index=False)

    print(f"{filename} berhasil dibuat dengan {target} dokumen")
