import flet as ft
import api_client
from theme import titulo, subtitulo, botao_grande, campo_texto, fundo_pagina, VERDE, FONTE_CORPO


def build_login_view(page: ft.Page, on_login_sucesso) -> ft.View:
    campo_email = campo_texto("E-mail", keyboard_type=ft.KeyboardType.EMAIL)
    campo_senha = campo_texto("Senha", password=True)
    mensagem_erro = ft.Text("", color="#B00020", size=FONTE_CORPO, text_align=ft.TextAlign.CENTER)

    def fazer_login(e):
        mensagem_erro.value = ""
        if not campo_email.value or not campo_senha.value:
            mensagem_erro.value = "Preencha e-mail e senha."
            page.update()
            return
        try:
            resultado = api_client.login(campo_email.value.strip(), campo_senha.value)
            on_login_sucesso(resultado)
        except api_client.ApiError as err:
            mensagem_erro.value = err.mensagem
            page.update()

    return ft.View(
        route="/login",
        controls=[
            fundo_pagina(
                ft.Container(height=20),
                titulo("Entrar"),
                subtitulo("Acesse sua conta para continuar."),
                campo_email,
                campo_senha,
                mensagem_erro,
                botao_grande("Login", on_click=fazer_login),
                ft.TextButton(
                    content=ft.Text("Esqueci a senha", size=FONTE_CORPO, color=VERDE),
                    on_click=lambda e: page.go("/recuperar-senha"),
                ),
                ft.TextButton(
                    content=ft.Text("Realizar cadastro", size=FONTE_CORPO, color=VERDE),
                    on_click=lambda e: page.go("/cadastro"),
                ),
            )
        ],
    )
