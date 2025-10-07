
class filme:
    def __init__(self, id: int, titulo: str, diretor: str, ano:int):
        if not titulo:
            raise ValueError("Todo filme tem que ter um titulo.")
        if not diretor:
            raise ValueError("Todo filme tem um diretor.")
        if ano < 1888:
            raise ValueError("Não existe nenhum filme antes do ano 1888")
        

        self.id = id
        self.titulo = titulo
        self.diretor= diretor
        self.ano = ano
        
        
def __eq__(self, other):
    return self.__dict__ == other.__dict__
