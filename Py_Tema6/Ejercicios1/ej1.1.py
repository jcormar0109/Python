with open("frases.txt", "r", encoding="utf-8") as f:
    for i, linea in enumerate(f, start=1):
        print(f"Línea {i}: {linea.strip()}")
