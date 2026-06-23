import flet as ft
import api_client
from theme import titulo, fundo_pagina, VERDE


def build_idoso_agendar_view(page: ft.Page) -> ft.View:
    lista = ft.Column(spacing=14)

    try:
        medicos = api_client.listar_profissionais_disponiveis()
    except api_client.ApiError as err:
        medicos = []
        lista.controls.append(ft.Text(err.mensagem, color="#B00020", size=18))

    if not medicos:
        lista.controls.append(ft.Text("Nenhum médico disponível no momento.", size=18, color="#333333"))
    else:
        for m in medicos:
            lista.controls.append(
                ft.Container(
                    content=ft.Row(
                        [
                            ft.Column(
                                [
                                    ft.Text(m["nome"], size=20, weight=ft.FontWeight.BOLD, color="#000000"),
                                    ft.Text(m.get("especialidade") or "", size=16, color="#333333"),
                                ],
                                expand=True,
                            ),
                            ft.ElevatedButton(
                                "Agendar Horário",
                                style=ft.ButtonStyle(bgcolor=VERDE, color="#FFFFFF"),
                                on_click=lambda e, nome=m["nome"]: page.open(
                                    ft.SnackBar(ft.Text(f"Em breve: seleção de horários para {nome}."))
                                ),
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
        route="/idoso/agendar",
        controls=[
            fundo_pagina(
                ft.Row(
                    [
                        ft.IconButton(icon=ft.icons.ARROW_BACK, icon_color="#000000", icon_size=30, on_click=lambda e: page.go("/idoso/home")),
                        ft.Container(content=titulo("Escolha o Médico"), expand=True),
                    ]
                ),
                lista,
            )
        ],
    )
