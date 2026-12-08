# 06 — Git e GitHub

## Diferença
- Git: sistema de controle de versão que registra alterações no projeto.
- GitHub: plataforma online para hospedar repositórios Git e colaborar.

## Conceitos
- Repositório: local onde ficam os arquivos e o histórico do projeto.
- Commit: registro de um conjunto de alterações.
- Branch: linha de desenvolvimento independente.
- Merge: união de alterações entre branches.
- Clone: cópia de um repositório remoto para o computador.
- Push: envia commits locais para o repositório remoto.
- Pull: busca e integra alterações do remoto.
- README: arquivo que apresenta e explica o projeto.

## Comandos básicos
```bash
git init
git status
git add .
git commit -m "Primeiro commit"
git branch
git switch -c nova-funcionalidade
git remote add origin URL_DO_REPOSITORIO
git push -u origin main
git pull
```

Para baixar um repositório:
```bash
git clone URL_DO_REPOSITORIO
```

## Fluxo comum
1. Verificar alterações com `git status`.
2. Preparar arquivos com `git add`.
3. Criar um commit com `git commit`.
4. Enviar para o GitHub com `git push`.

## Atenção
- Commit registra alterações no histórico local; push envia os commits ao remoto.
- Não coloque senhas, tokens ou dados pessoais em repositórios.
- Confira a branch antes de enviar alterações.
