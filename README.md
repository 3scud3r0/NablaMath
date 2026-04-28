# NablaMath

NablaMath está em evolução ativa para sair de um script monolítico e virar uma biblioteca Python extensa e profissional.

## Estrutura atual (expandida)

```text
.
├── NablaMath_All_Modules_LaTeX_Professional.py   # shim legado
├── pyproject.toml
├── nablamath/
│   ├── __init__.py
│   ├── __main__.py
│   ├── cli.py
│   ├── engine.py
│   ├── core.py
│   ├── config.py
│   ├── constants.py
│   ├── exceptions.py
│   ├── version.py
│   ├── build/         # run_pdflatex, merge_pdfs
│   ├── render/        # LatexDocument, PDFBuildResult
│   ├── physics/       # funções puras reutilizáveis
│   ├── reporting/     # manifest e metadados
│   ├── utils/         # filesystem/text
│   ├── templates/
│   └── modules/       # domínios públicos
├── examples/
└── tests/
```

## O que avançou nesta fase

- Extração real da camada de infraestrutura de PDF para `build/pdf_tools.py`.
- Extração de documento LaTeX para `render/latex_document.py`.
- `modules/calculator.py` agora é módulo independente e funcional (não só proxy).
- `modules/orbital.py` ganhou `OrbitalQuickSimulator` para estimativas rápidas sem stack pesada.
- `modules/relativity.py` ganhou `RelativityBasics` para fórmulas rápidas.
- API pública atualizada com novos símbolos.

## Uso rápido

```bash
python -m nablamath --help
python -m nablamath --describe
```

```python
from nablamath.modules.orbital import OrbitalQuickSimulator

sim = OrbitalQuickSimulator()
print(sim.estimate())
```

## Próximos passos

1. Migrar também `OrbitalModule` e `RelativityModule` completos para fora de `core.py`.
2. Acrescentar benchmarks e testes de regressão numérica para validação contínua.
3. Publicar documentação de API com exemplos por domínio.
