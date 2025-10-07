from app.model import filme 

class filmeRepository:
    def __init__(self):
        self.filmes = {}

    def criar(self, filme: filme):
        if filme.id in self.filmes:
            raise ValueError("Filme com esse ID já cadastrado")
        self.filmes[filme.id] = filme
        return filme 

    def atualizar(self, id: int, titulo=None, diretor=None, ano=None):
        filme = self.buscar(id)
        if not filme:
            raise ValueError("Filme não encontrado")
        if titulo:
            filme.titulo = titulo
        if diretor:
            filme.diretor = diretor
        if ano:
            if ano < 1888:
                raise ValueError("Ano invalido para um filme")
            filme.ano = ano
        return filme

    def deletar(self, id: int):
        if id not in self.filmes:
            raise ValueError("Filme não encontrado") 
        del self.filmes[id]   
