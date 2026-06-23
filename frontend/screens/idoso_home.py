import flet as ft
from theme import titulo, subtitulo, botao_grande, fundo_pagina, VERDE
from session import sessao


def build_idoso_home_view(page: ft.Page) -> ft.View:
    def sair(e):
        sessao.limpar()
        page.go("/")

    return ft.View(
        route="/idoso/home",
        controls=[
            fundo_pagina(
                ft.Container(height=10),
                ft.Row(
                    [
                        ft.Icon(ft.icons.PERSON, color=VERDE, size=40),
                        ft.Text(f"Olá, {sessao.nome or ''}!", size=24, weight=ft.FontWeight.BOLD, color="#000000"),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=10,
                ),
                subtitulo("O que você gostaria de fazer hoje?"),
                ft.Container(height=10),
                botao_grande(
                    "Agendar Consulta",
                    icon=ft.icons.CALENDAR_MONTH,
                    on_click=lambda e: page.go("/idoso/agendar"),
                ),
                botao_grande(
                    "Medicamentos",
                    icon=ft.icons.MEDICATION,
                    on_click=lambda e: page.go("/idoso/medicamentos"),
                ),
                botao_grande(
                    "Visualizar Histórico",
                    icon=ft.icons.HISTORY,
                    on_click=lambda e: page.go("/idoso/historico"),
                ),
                ft.Container(height=10),
                botao_grande(
                    "Contatar Equipe Responsável",
                    icon=ft.icons.SUPPORT_AGENT,
                    cor_fundo="#FFFFFF",
                    cor_texto=VERDE,
                ),
                botao_grande(
                    "Abrir Chamada",
                    icon=ft.icons.EMERGENCY,
                    cor_fundo="#B00020",
                ),
                ft.TextButton(
                    content=ft.Text("Sair", size=18, color="#666666"),
                    on_click=sair,
                ),
            )
        ],
    )
