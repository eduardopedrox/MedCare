import flet as ft
import api_client
from theme import titulo, subtitulo, botao_grande, campo_texto, fundo_pagina, FONTE_CORPO

MODALIDADES = [
    ("idoso", "Idoso"),
    ("medico", "Médico"),
    ("cuidador", "Cuidador"),
    ("personal", "Personal / Educador Físico"),
    ("nutricionista", "Nutricionista"),
]


def build_cadastro_view(page: ft.Page, on_cadastro_sucesso) -> ft.View:
    campo_nome = campo_texto("Nome completo")
    campo_telefone = campo_texto("Telefone", keyboard_type=ft.KeyboardType.PHONE)
    campo_email = campo_texto("E-mail", keyboard_type=ft.KeyboardType.EMAIL)
    campo_senha = campo_texto("Senha", password=True)

    seletor_modalidade = ft.Dropdown(
        label="Escolha sua modalidade",
        options=[ft.dropdown.Option(key=k, text=t) for k, t in MODALIDADES],
        text_size=FONTE_CORPO,
        border_color="#008000",
    )

    # --- Campos dinâmicos (mudam conforme a modalidade escolhida) ---
    campo_data_nascimento = campo_texto("Data de nascimento (AAAA-MM-DD)")  # idoso
    campo_registro = campo_texto("Registro profissional (CRM / CRN / CREF)")  # medico/nutri/personal
    campo_especialidade = campo_texto("Especialidade")  # medico/nutri/personal

    container_campos_dinamicos = ft.Column([], spacing=20)

    def atualizar_campos_dinamicos(e=None):
        modalidade = seletor_modalidade.value
        container_campos_dinamicos.controls.clear()

        if modalidade == "idoso":
            container_campos_dinamicos.controls.append(campo_data_nascimento)
        elif modalidade in ("medico", "nutricionista", "personal"):
            container_campos_dinamicos.controls.append(campo_registro)
            container_campos_dinamicos.controls.append(campo_especialidade)
        elif modalidade == "cuidador":
            container_campos_dinamicos.controls.append(
                ft.Text(
                    "Após o cadastro, você poderá vincular os idosos sob sua responsabilidade.",
                    size=FONTE_CORPO,
                    color="#333333",
                )
            )
        page.update()

    seletor_modalidade.on_change = atualizar_campos_dinamicos

    mensagem_erro = ft.Text("", color="#B00020", size=FONTE_CORPO, text_align=ft.TextAlign.CENTER)

    def fazer_cadastro(e):
        mensagem_erro.value = ""
        
        # Validação de campos obrigatórios
        nome = campo_nome.value.strip() if campo_nome.value else ""
        telefone = campo_telefone.value.strip() if campo_telefone.value else ""
        email = campo_email.value.strip() if campo_email.value else ""
        senha = campo_senha.value.strip() if campo_senha.value else ""
        modalidade = seletor_modalidade.value
        
        if not all([nome, telefone, email, senha, modalidade]):
            mensagem_erro.value = "Preencha todos os campos obrigatórios."
            page.update()
            return
        
        # Validação de email básica
        if "@" not in email or "." not in email.split("@")[-1]:
            mensagem_erro.value = "Email inválido. Use um email válido (ex: usuario@example.com)."
            page.update()
            return
        
        # Validação de senha
        if len(senha) < 6:
            mensagem_erro.value = "A senha deve ter pelo menos 6 caracteres."
            page.update()
            return

        payload = {
            "nome": nome,
            "telefone": telefone,
            "email": email,
            "senha": senha,
            "modalidade": modalidade,
        }

        if modalidade == "idoso" and campo_data_nascimento.value:
            payload["data_nascimento"] = campo_data_nascimento.value.strip()
        elif modalidade in ("medico", "nutricionista", "personal"):
            registro = campo_registro.value.strip() if campo_registro.value else ""
            especialidade = campo_especialidade.value.strip() if campo_especialidade.value else ""
            if not registro or not especialidade:
                mensagem_erro.value = "Preencha registro profissional e especialidade."
                page.update()
                return
            payload["registro_profissional"] = registro
            payload["especialidade"] = especialidade

        try:
            resultado = api_client.cadastrar(payload)
            on_cadastro_sucesso(resultado)
        except api_client.ApiError as err:
            mensagem_erro.value = err.mensagem
            page.update()

    return ft.View(
        route="/cadastro",
        controls=[
            fundo_pagina(
                ft.Container(height=10),
                titulo("Criar conta"),
                subtitulo("Preencha seus dados para começar."),
                campo_nome,
                campo_telefone,
                campo_email,
                campo_senha,
                seletor_modalidade,
                container_campos_dinamicos,
                mensagem_erro,
                botao_grande("Cadastro", on_click=fazer_cadastro),
                ft.TextButton(
                    content=ft.Text("Já tenho conta — fazer login", size=FONTE_CORPO, color="#008000"),
                    on_click=lambda e: page.go("/login"),
                ),
            )
        ],
    )
