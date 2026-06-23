"""Estado de sessão em memória — guarda o token e dados do usuário logado."""


class Sessao:
    def __init__(self):
        self.token: str | None = None
        self.usuario_id: int | None = None
        self.nome: str | None = None
        self.modalidade: str | None = None

    def definir(self, dados: dict):
        self.token = dados["access_token"]
        self.usuario_id = dados["usuario_id"]
        self.nome = dados["nome"]
        self.modalidade = dados["modalidade"]

    def limpar(self):
        self.token = None
        self.usuario_id = None
        self.nome = None
        self.modalidade = None

    def autenticado(self) -> bool:
        return self.token is not None


sessao = Sessao()
