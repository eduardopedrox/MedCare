import flet as ft

# CORES DO DESIGN SYSTEM (Seção 3)
COR_PRINCIPAL = "#008000"
COR_FUNDO = "#98FB98"
COR_TEXTO = "#000000"

def criar_botao_acessivel(texto, icone, on_click):
    """Requisito 4: Botões grandes e fontes ampliadas"""
    return ft.ElevatedButton(
        content=ft.Row([
            ft.Icon(name=icone, color=ft.colors.WHITE, size=30),
            ft.Text(texto, size=24, weight=ft.FontWeight.BOLD, color=ft.colors.WHITE)
        ], alignment=ft.MainAxisAlignment.START),
        style=ft.ButtonStyle(
            bgcolor=COR_PRINCIPAL,
            padding=ft.padding.all(20),
            shape=ft.RoundedRectangleBorder(radius=15),
        ),
        on_click=on_click,
        width=400,
        height=80
    )

def DashboardScreen(page: ft.Page, usuario_logado: dict):
    page.bgcolor = COR_FUNDO
    page.scroll = "adaptive"
    
    conteudo = ft.Column(horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=20)
    
    # Cabeçalho Acolhedor
    conteudo.controls.append(
        ft.Text(f"Olá, {usuario_logado['nome']}!", size=32, weight=ft.FontWeight.BOLD, color=COR_TEXTO)
    )

    modalidade = usuario_logado.get("modalidade")

    # ----- PERFIL: IDOSO -----
    if modalidade == "idoso":
        conteudo.controls.extend([
            ft.Text("Seu painel de saúde", size=20, color=COR_TEXTO),
            criar_botao_acessivel("Agendar Consulta", ft.icons.CALENDAR_MONTH, lambda e: page.go("/idoso/agendar")),
            criar_botao_acessivel("Meus Remédios", ft.icons.MEDICATION, lambda e: page.go("/idoso/medicamentos")),
            criar_botao_acessivel("Meus Documentos", ft.icons.PICTURE_AS_PDF, lambda e: page.go("/idoso/documentos")),
            
            # Botão de SOS (Requisito de Funcionalidade Geral)
            ft.ElevatedButton(
                "🚨 AJUDA URGENTE (SOS)", 
                bgcolor=ft.colors.RED_700, color=ft.colors.WHITE, 
                width=400, height=80,
                style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=15)),
                on_click=lambda e: print("Notificação push enviada para cuidadores!")
            )
        ])

    # ----- PERFIL: CUIDADOR -----
    elif modalidade == "cuidador":
        conteudo.controls.extend([
            ft.Text("Painel do Cuidador", size=20, color=COR_TEXTO),
            criar_botao_acessivel("Selecionar Idoso", ft.icons.PEOPLE, lambda e: page.go("/cuidador/selecionar")),
            criar_botao_acessivel("Mensagens da Equipe", ft.icons.MESSAGE, lambda e: page.go("/mensagens")),
        ])

    # ----- PERFIL: MÉDICO -----
    elif modalidade == "medico":
        conteudo.controls.extend([
            ft.Text("Painel Médico", size=20, color=COR_TEXTO),
            criar_botao_acessivel("Meus Pacientes", ft.icons.PERSON_SEARCH, lambda e: page.go("/medico/pacientes")),
            criar_botao_acessivel("Agenda", ft.icons.CALENDAR_TODAY, lambda e: page.go("/medico/agenda")),
            criar_botao_acessivel("Enviar Receita (PDF)", ft.icons.UPLOAD_FILE, lambda e: page.go("/medico/upload_receita")),
        ])
        
    # ----- PERFIL: NUTRICIONISTA / PERSONAL -----
    elif modalidade in ["nutricionista", "personal"]:
        conteudo.controls.extend([
            ft.Text("Painel do Profissional", size=20, color=COR_TEXTO),
            criar_botao_acessivel("Lista de Pacientes", ft.icons.LIST, lambda e: page.go("/profissional/pacientes")),
            criar_botao_acessivel("Registrar Desempenho", ft.icons.TRENDING_UP, lambda e: page.go("/profissional/desempenho")),
            criar_botao_acessivel("Upload de Planos (PDF)", ft.icons.FILE_UPLOAD, lambda e: page.go("/profissional/upload")),
        ])

    return ft.View(
        "/dashboard",
        [
            ft.Container(
                content=conteudo,
                padding=30,
                alignment=ft.alignment.top_center
            )
        ]
    )