import sys, json
from .core import analizar_dict

def main():
    fecha = sys.argv[1] if len(sys.argv) > 1 else "2026-12-02"
    print(json.dumps(analizar_dict(fecha), indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
