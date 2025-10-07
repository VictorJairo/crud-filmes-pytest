import pytest
from app.models import filme
from app.repository import filmeRepository


def test_criar_filme_sucesso():
    repo = filmeRepository()
    f = filme(1, "O Sétimo Selo", "Ingmar Bergman", 1959)
    repo.criar(f)
    assert repo.buscar (1) == f

def test_criar_filme_titulo_vazio():
    with pytest.raises(ValueError, match="Titulo do filme não pode ser vazio"):
        filme(2, "", "Diretor", 2000)

def test_criar_filme_ano_invalido():
    with pytest.raises(ValueError, match="Ano invalido para um filme"):
        filme(3, "Descobrimento Das Americas", "Diretor", 1500)   

def test_atualizar_filme():
    repo = filmeRepository()
    f = filme (4, "Hobbit" "Peter Jackson", 2012)
    repo.criar(f)
    repo.atualizar(4, titulo = "Hobbit 2", ano = 2013)
    atualizado = repo.buscar(4)
    assert atualizado.titulo == "Hobbit 2"
    assert atualizado.ano == 2013            

def test_deletar_filme():
    repo = filmeRepository()
    f = filme(5, "It's a Wonderful Life", "Frank Capra", 1946)
    repo.criar(f)
    repo.deletar(5)
    assert repo.buscar(5) is None