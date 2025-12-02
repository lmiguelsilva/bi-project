import kagglehub
import os
import shutil

RAW_PATH = "data/raw"

# 1. Baixar dataset
print("⬇️ Baixando dataset da Olist...")
path = kagglehub.dataset_download("olistbr/brazilian-ecommerce")
print("📍 Arquivos baixados em:", path)

# 2. Criar pasta data/raw se não existir
os.makedirs(RAW_PATH, exist_ok=True)

# 3. Copiar todos os CSVs para data/raw
for file in os.listdir(path):
    if file.endswith(".csv"):
        src = os.path.join(path, file)
        dst = os.path.join(RAW_PATH, file)
        shutil.copy(src, dst)
        print(f"📁 Copiado: {file}")

print("\n✅ Download finalizado e arquivos movidos para data/raw/")


