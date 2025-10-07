# CRUD de Filmes

Pequeno projeto que implementa um C.R.U.D de filmes em memória com testes unitários usando PYTEST.

## Regras de Negócio testadas
- Não é permitido adicionar um filme com titulo vazio.
- Não é permitido adicionar um filme sem diretor
- Não é permitido criar filme com ano anterior a 1888.
- Não é permitido criar filme com ID duplicado.
- É possivel atualizar titulo, diretor e ano dos filmes adicionados.
- É possivel deletar filmes adicionados.

## Como Executar o Projeto
 No terminal, execute a seguinte sequência:

```bash
git clone https://github.com/VictorJairo/crud-filmes-pytest.git
cd crud_filmes
pip install -r requirements.txt
python -m pytest
python -m pytest --cov=app --cov-report=term-missing
```


## Print do Relatório de Cobertura de Testes

![Cobertura](coverage.png)

