import flet as ft
import api_client
from theme import titulo, subtitulo, botao_grande, campo_texto, fundo_pagina, FONTE_CORPO, VERDE


def build_recuperar_senha_view(page: ft.Page) -> ft.View:
    campo_email = campo_texto("E-mail", keyboard_type=ft.KeyboardType.EMAIL)
    mensagem = ft.Text("", color="#B00020", size=FONTE_CORPO, text_align=ft.TextAlign.CENTER)

    def enviar_requisicao(e):
        if not campo_email.value:
            mensagem.value = "Preencha o e-mail para continuar."
        else:
            mensagem.value = "Funcionalidade de recuperação em breve. Verifique seu e-mail."
        page.update()

    return ft.View(
        route="/recuperar-senha",
        controls=[
            fundo_pagina(
                ft.Container(height=20),
                titulo("Recuperar senha"),
                subtitulo("Informe seu e-mail e receba instruções para redefinir a senha."),
                campo_email,
                mensagem,
                botao_grande("Enviar", on_click=enviar_requisicao),
                ft.TextButton(
                    content=ft.Text("Voltar para login", size=FONTE_CORPO, color=VERDE),
                    on_click=lambda e: page.go("/login"),
                ),
            )
        ],
    )
