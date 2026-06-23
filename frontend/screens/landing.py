import flet as ft
from theme import VERDE, PRETO, titulo, subtitulo, botao_grande, fundo_pagina


def build_landing_view(page: ft.Page) -> ft.View:
    return ft.View(
        route="/",
        controls=[
            fundo_pagina(
                ft.Container(height=40),
                ft.Icon(ft.icons.FAVORITE, color=VERDE, size=72),
                titulo("MedCare Senes"),
                subtitulo("Cuidado, autonomia e bem-estar para você e quem você ama."),
                ft.Container(height=30),
                botao_grande("Cadastro", on_click=lambda e: page.go("/cadastro")),
                botao_grande(
                    "Login",
                    on_click=lambda e: page.go("/login"),
                    cor_fundo="#FFFFFF",
                    cor_texto=VERDE,
                ),
            )
        ],
    )
