# prova-viva

um runner pequeno pra testar endpoints HTTP usando cenarios em JSON.

a ideia e bem simples: escrever o que a API deveria responder, rodar os cenarios e receber um relatorio dizendo o que passou ou quebrou. sem Postman, sem conta em servico externo.

## o que tem aqui

- cenarios declarativos em JSON
- runner de testes HTTP
- validacao de status code e campos obrigatorios
- relatorio em Markdown
- testes unitarios do validador

## requisitos

- Python 3.11 ou mais novo
- uma API rodando pra testar
- nenhum pacote externo

## como funciona

os testes ficam em um arquivo JSON. cada cenario diz qual URL chamar, qual metodo usar e o que espera receber de volta.

o runner executa a request, pega o status HTTP e tenta ler o body como JSON. depois o validador compara o status recebido com o esperado e confere se os campos obrigatorios existem. no final ele imprime um relatorio em Markdown com `OK` ou `FALHA` por cenario.

## rodando

```bash
python -m prova_viva examples/cenarios.json
```

## testes

```bash
python -m unittest discover -s tests
```

## notas

eu gosto desse formato porque o teste fica facil de versionar junto com o codigo. se algo quebra, da pra repetir o mesmo cenario sem depender de clique ou configuracao escondida.
