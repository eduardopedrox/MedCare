"""
Design system do MedCare Senes.

Paleta (Seção 3 do spec):
- Verde      #008000  -> cor principal (botões, destaques, marca)
- Verde claro #98FB98  -> fundo suave de contraste
- Preto      #000000  -> texto / contraste

Regras de acessibilidade (Seção 4) aplicadas globalmente:
- Fontes ampliadas
- Botões grandes com área de toque ampla
- Cores contrastantes
- Espaçamento generoso
"""
import flet as ft

VERDE = "#008000"
VERDE_CLARO = "#98FB98"
PRETO = "#000000"
BRANCO = "#FFFFFF"
CINZA_TEXTO = "#333333"

# Tamanhos de fonte ampliados (acessibilidade — idosos)
FONTE_TITULO = 30
FONTE_SUBTITULO = 22
FONTE_CORPO = 18
FONTE_BOTAO = 20

# Altura mínima de toque recomendada para botões acessíveis
ALTURA_BOTAO = 64
ALTURA_CAMPO = 56
ESPACAMENTO = 20


def botao_grande(texto: str, on_click=None, cor_fundo: str = VERDE, cor_texto: str = BRANCO, icon=None):
    """Botão grande, alto contraste, conforme requisitos de acessibilidade."""
    return ft.ElevatedButton(
        content=ft.Row(
            [
                ft.Icon(icon, color=cor_texto, size=26) if icon else ft.Container(),
                ft.Text(texto, size=FONTE_BOTAO, weight=ft.FontWeight.BOLD, color=cor_texto),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10,
        ),
        on_click=on_click,
        style=ft.ButtonStyle(
            bgcolor=cor_fundo,
            shape=ft.RoundedRectangleBorder(radius=14),
            padding=ft.padding.symmetric(vertical=18, horizontal=24),
        ),
        height=ALTURA_BOTAO,
        width=float("inf"),
    )


def campo_texto(label: str, password: bool = False, keyboard_type=None):
    """Campo de texto grande e de alto contraste."""
    return ft.TextField(
        label=label,
        password=password,
        can_reveal_password=password,
        height=ALTURA_CAMPO,
        text_size=FONTE_CORPO,
        label_style=ft.TextStyle(size=FONTE_CORPO, color=CINZA_TEXTO),
        border_color=VERDE,
        focused_border_color=VERDE,
        border_radius=10,
        keyboard_type=keyboard_type,
        content_padding=ft.padding.symmetric(horizontal=16, vertical=14),
    )


def titulo(texto: str):
    return ft.Text(texto, size=FONTE_TITULO, weight=ft.FontWeight.BOLD, color=PRETO, text_align=ft.TextAlign.CENTER)


def subtitulo(texto: str):
    return ft.Text(texto, size=FONTE_SUBTITULO, color=CINZA_TEXTO, text_align=ft.TextAlign.CENTER)


def fundo_pagina(*controles, scroll=True):
    """Container padrão de página: fundo verde-claro suave, espaçamento generoso."""
    return ft.Container(
        content=ft.Column(
            controles,
            spacing=ESPACAMENTO,
            scroll=ft.ScrollMode.AUTO if scroll else None,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
        bgcolor=VERDE_CLARO,
        padding=24,
        expand=True,
    )
