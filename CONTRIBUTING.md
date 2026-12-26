# Guia de Contribuição

Obrigado por contribuir com este projeto! Abaixo está o fluxo padrão de colaboração open source no GitHub.

## Fluxo de contribuição

1. **Abra ou escolha uma Issue** descrevendo a melhoria, documentação ou correção desejada.
2. **Faça um Fork** deste repositório para a sua conta do GitHub.
3. **Clone o seu fork** ou abra um **GitHub Codespace** diretamente pelo navegador (para edições simples, você também pode pressionar `.` para abrir o `github.dev`).
4. **Crie uma branch** específica para a sua alteração:
   ```bash
   git checkout -b feat/minha-contribuicao
   ```
5. **Faça suas alterações e valide os testes** (localmente ou via Docker).
6. **Faça commit e push** para o seu fork (`origin`):
   ```bash
   git add .
   git commit -m "feat: descreve sua contribuicao"
   git push -u origin feat/minha-contribuicao
   ```
7. **Abra um Pull Request** para a branch `main` do repositório original, referenciando a Issue relacionada com `#<numero>`.

## Boas práticas

- Mantenha cada Pull Request focado em uma única tarefa.
- Use mensagens de commit claras e objetivas.
- Não inclua credenciais, tokens ou arquivos temporários.
