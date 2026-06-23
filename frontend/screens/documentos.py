import flet as ft
import api_client
from theme import titulo, fundo_pagina, VERDE
from session import sessao


def build_documentos_view(page: ft.Page) -> ft.View:
    documentos_coluna = ft.Column(spacing=14)

    try:
        documentos = api_client.listar_documentos(sessao.token)
    except api_client.ApiError as err:
        documentos = []
        documentos_coluna.controls.append(ft.Text(err.mensagem, color="#B00020", size=18))

    if not documentos:
        documentos_coluna.controls.append(
            ft.Text("Nenhum documento encontrado.", size=18, color="#333333")
        )
    else:
        for doc in documentos:
            documentos_coluna.controls.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Column(
                                [
                                    ft.Text(doc["tipo"].capitalize(), size=20, weight=ft.FontWeight.BOLD, color="#000000"),
                                    ft.Text(f"Criado em: {doc['data_criacao']}", size=18, color="#333333"),
                                ],
                                expand=True,
                            ),
                            ft.ElevatedButton(
                                "Baixar",
                                style=ft.ButtonStyle(bgcolor=VERDE, color="#FFFFFF"),
                                on_click=lambda e, doc_id=doc["id"]: page.open(f"{api_client.API_BASE_URL}/documentos/download/{doc_id}")
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    ),
                    bgcolor="#FFFFFF",
                    padding=16,
                    border_radius=12,
                    border=ft.border.all(2, VERDE),
                )
            )

    return ft.View(
        route="/idoso/documentos",
        controls=[
            fundo_pagina(
                ft.Row(
                    [
                        ft.IconButton(icon=ft.icons.ARROW_BACK, icon_color="#000000", icon_size=30, on_click=lambda e: page.go("/dashboard")),
                        ft.Container(content=titulo("Meus Documentos"), expand=True),
                    ]
                ),
                documentos_coluna,
            )
        ],
    )
