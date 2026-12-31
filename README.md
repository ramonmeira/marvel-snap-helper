# Marvel Snap Helper

Catálogo pessoal de cartas do Marvel Snap para planejar a ordem de aquisição das que faltam.
É uma única página HTML, sem servidor nem dependências. As imagens das cartas são carregadas do Marvel Snap Zone.

## Usar

Abra `Ranking de cartas.html` no navegador. A fila fica salva no próprio navegador (`localStorage`), não neste repositório; use o botão "Salvar backup" para guardar uma cópia.

## Alterar

Edite `src/pagina.html` ou os arquivos em `dados/`, nunca a página gerada, e rode (Python 3, só biblioteca padrão):

```
python build.py
```

| Arquivo | Conteúdo |
| --- | --- |
| `src/pagina.html` | HTML, CSS e JavaScript da página |
| `dados/cartas.json` | Cartas e coleção em 27/12/2026 |
| `dados/notas.json` | Notas iniciais (1, 2, 3, A a F, A1, A2...) vindas da planilha |
| `build.py` | Junta tudo em `Ranking de cartas.html` |

Projeto de fã, sem vínculo com a Marvel, a Second Dinner ou o Marvel Snap Zone.

## Licença

O código está sob a [licença MIT](LICENSE). Os nomes, textos e imagens das cartas pertencem aos respectivos donos e não são cobertos por ela.
