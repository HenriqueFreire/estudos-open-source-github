# Estudos Open Source com GitHub

Repositório prático para demonstrar o uso de recursos de colaboração do **GitHub** em um projeto **open source**, desenvolvido como entrega do Lab Project **Utilizando Recursos do GitHub em um Projeto Open Source** da **Formação GitHub Certification** (DIO).

## Recursos do GitHub demonstrados

- **Issues e Templates:** modelos prontos em [`.github/ISSUE_TEMPLATE/`](./.github/ISSUE_TEMPLATE/) para sugestões de melhoria e reporte de bugs.
- **Pull Requests e Template:** guia de envio padronizado em [`.github/pull_request_template.md`](./.github/pull_request_template.md).
- **Guia de Contribuição:** passo a passo de *Fork*, *Branch*, *Commit*, *Push* e *Pull Request* em [`CONTRIBUTING.md`](./CONTRIBUTING.md).
- **GitHub Projects (Kanban):** organização de tarefas em colunas (*Backlog*, *In Progress*, *Review*, *Done*) vinculadas a Issues e PRs.
- **GitHub Wiki:** documentação complementar estruturada em páginas e subseções em Markdown.
- **Codespaces / `github.dev`:** suporte a edição e execução diretamente no navegador.

## Estrutura do projeto

```text
estudos-open-source-github/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── reportar-bug.md
│   │   └── sugestao-melhoria.md
│   └── pull_request_template.md
├── exercicios/
│   └── 01_lista_compras.py
├── tests/
│   └── test_exercicios.py
├── CONTRIBUTING.md
├── Dockerfile
└── README.md
```

## Como executar o exemplo e os testes

### Com Python local
```bash
python3 exercicios/01_lista_compras.py
python3 -m unittest discover -s tests -v
```

### Com Docker
```bash
docker build -t estudos-open-source-github .
docker run --rm estudos-open-source-github
```

## Como contribuir

Confira o guia completo em [`CONTRIBUTING.md`](./CONTRIBUTING.md) antes de abrir uma Issue ou Pull Request.
