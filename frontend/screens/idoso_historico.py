import flet as ft
import api_client
from theme import titulo, fundo_pagina, VERDE
from session import sessao


def build_idoso_historico_view(page: ft.Page) -> ft.View:
    lista = ft.Column(spacing=14)

    try:
        consultas = api_client.listar_historico(sessao.token)
    except api_client.ApiError as err:
        consultas = []
        lista.controls.append(ft.Text(err.mensagem, color="#B00020", size=18))

    if not consultas:
        lista.controls.append(
            ft.Text("Nenhuma consulta concluída ainda.", size=18, color="#333333")
        )
    else:
        for c in consultas:
            lista.controls.append(
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text(f"Data: {c['data']} às {c['horario']}", size=20, weight=ft.FontWeight.BOLD, color="#000000"),
                            ft.Text(c.get("anotacoes") or "Sem anotações registradas.", size=18, color="#333333"),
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
        route="/idoso/historico",
        controls=[
            fundo_pagina(
                ft.Row(
                    [
                        ft.IconButton(icon=ft.icons.ARROW_BACK, icon_color="#000000", icon_size=30, on_click=lambda e: page.go("/idoso/home")),
                        ft.Container(content=titulo("Histórico de Consultas"), expand=True),
                    ]
                ),
                lista,
            )
        ],
    )
