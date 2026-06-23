import flet as ft

from session import sessao
from screens.landing import build_landing_view
from screens.login import build_login_view
from screens.cadastro import build_cadastro_view
from screens.recuperar_senha import build_recuperar_senha_view
from screens.dashboard import DashboardScreen
from screens.documentos import build_documentos_view
from screens.idoso_home import build_idoso_home_view
from screens.idoso_medicamentos import build_idoso_medicamentos_view
from screens.idoso_historico import build_idoso_historico_view
from screens.idoso_agendar import build_idoso_agendar_view


def main(page: ft.Page):
    page.title = "MedCare Senes"
    page.bgcolor = "#98FB98"
    page.theme = ft.Theme(font_family="Roboto")
    page.padding = 0

    def rota_pos_autenticacao():
        page.go("/dashboard")

    def on_login_sucesso(dados):
        sessao.definir(dados)
        rota_pos_autenticacao()

    def on_cadastro_sucesso(dados):
        sessao.definir(dados)
        rota_pos_autenticacao()

    def route_change(e: ft.RouteChangeEvent):
        page.views.clear()

        route = e.route or page.route

        if route == "/":
            page.views.append(build_landing_view(page))
        elif route == "/login":
            page.views.append(build_login_view(page, on_login_sucesso))
        elif route == "/cadastro":
            page.views.append(build_cadastro_view(page, on_cadastro_sucesso))
        elif route == "/recuperar-senha":
            page.views.append(build_recuperar_senha_view(page))
        elif route == "/idoso/home":
            if not sessao.autenticado():
                page.go("/login")
                return
            page.views.append(build_idoso_home_view(page))
        elif route == "/idoso/medicamentos":
            if not sessao.autenticado():
                page.go("/login")
                return
            page.views.append(build_idoso_medicamentos_view(page))
        elif route == "/idoso/historico":
            if not sessao.autenticado():
                page.go("/login")
                return
            page.views.append(build_idoso_historico_view(page))
        elif route == "/idoso/agendar":
            if not sessao.autenticado():
                page.go("/login")
                return
            page.views.append(build_idoso_agendar_view(page))
        elif route == "/dashboard":
            if not sessao.autenticado():
                page.go("/login")
                return
            page.views.append(DashboardScreen(page, {
                "nome": sessao.nome,
                "modalidade": sessao.modalidade,
            }))
        elif route == "/idoso/documentos":
            if not sessao.autenticado():
                page.go("/login")
                return
            page.views.append(build_documentos_view(page))
        else:
            page.views.append(build_landing_view(page))

        page.update()

    def view_pop(e: ft.ViewPopEvent):
        page.views.pop()
        top_view = page.views[-1]
        page.go(top_view.route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.go(page.route or "/")


ft.app(target=main)
