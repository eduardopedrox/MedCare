import flet as ft
import api_client
from theme import titulo, fundo_pagina, VERDE
from session import sessao


def build_idoso_medicamentos_view(page: ft.Page) -> ft.View:
    lista = ft.Column(spacing=14)

    try:
        medicamentos = api_client.listar_medicamentos(sessao.token)
    except api_client.ApiError as err:
        medicamentos = []
        lista.controls.append(ft.Text(err.mensagem, color="#B00020", size=18))

    if not medicamentos:
        lista.controls.append(
            ft.Text("Nenhum medicamento cadastrado ainda.", size=18, color="#333333")
        )
    else:
        for m in medicamentos:
            lista.controls.append(
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(m["nome"], size=22, weight=ft.FontWeight.BOLD, color="#000000"),
                            ft.Text(f"Dose: {m['dose']}", size=18, color="#333333"),
                            ft.Text(f"Horário: {m['horario']} — {m['frequencia']}", size=18, color="#333333"),
                        ],
                        spacing=4,
                    ),
                    bgcolor="#FFFFFF",
                    padding=18,
                    border_radius=12,
                    border=ft.border.all(2, VERDE),
                )
            )

    return ft.View(
        route="/idoso/medicamentos",
        controls=[
            fundo_pagina(
                ft.Row(
                    [
                        ft.IconButton(icon=ft.icons.ARROW_BACK, icon_color="#000000", icon_size=30, on_click=lambda e: page.go("/idoso/home")),
                        ft.Container(content=titulo("Meus Medicamentos"), expand=True),
                    ]
                ),
                lista,
            )
        ],
    )
