from pathlib import Path

print("=" * 50)
print("      AutoMind Bootstrap")
print("=" * 50)

pastas = [
    "app",
    "app/core",
    "app/static",
    "app/templates",
    "docs",
    "tests"
]

arquivos = [
    "run.py",
    "config.py",
    "requirements.txt",
    "README.md",
    ".gitignore"
]

for pasta in pastas:
    Path(pasta).mkdir(parents=True, exist_ok=True)
    print(f"[OK] Pasta criada: {pasta}")

for arquivo in arquivos:
    Path(arquivo).touch(exist_ok=True)
    print(f"[OK] Arquivo criado: {arquivo}")

print("\nProjeto inicializado com sucesso!")