"""Gera "Ranking de cartas.html" a partir de src/pagina.html e dos JSON em dados/."""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
CAMPOS = ("id", "nome", "custo", "poder", "habilidade", "origem", "pagina", "imagem_url")


def ler(caminho):
    return json.loads((RAIZ / caminho).read_text(encoding="utf-8"))


notas = ler("dados/notas.json")
cartas = []
for c in ler("dados/cartas.json")["cartas"]:
    carta = {k: c[k] for k in CAMPOS}
    if c["coletada"]:
        carta["tem"] = 1
    if c["id"] in notas:
        carta["nota"] = notas[c["id"]]
    cartas.append(carta)

# "<" escapado para que nenhum texto de carta feche a tag <script>
dados = json.dumps(cartas, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
html = (RAIZ / "src/pagina.html").read_text(encoding="utf-8").replace("__DATA__", dados)
(RAIZ / "Ranking de cartas.html").write_bytes(html.encode("utf-8"))
print(f"{len(cartas)} cartas")
