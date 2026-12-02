import flet as ft


# Cores principais da identidade visual da SmartLuup.
# Base: o azul do logo (BRAND) + azul-marinho profundo + amarelo para as acoes.
BRAND = "#0950C2"      # azul da marca (fundo da hero e da chamada final)
NAVY = "#0A1430"       # fundo geral do site
BG = NAVY
PANEL = "#13224D"      # fundo dos cards
BLUE = "#6EA2FF"       # azul claro para textos de destaque (legivel no fundo escuro)
SIGNAL = "#FFC93C"     # amarelo dos botoes principais e numeros
WHITE = "#FFFFFF"
MUTED = "#B4C0DA"      # texto secundario
LINE = "#26386B"       # linhas e bordas discretas
CYAN = "#7CC4FF"
GREEN = "#34D399"
PURPLE = "#3D6FE0"     # mantido por compatibilidade; agora e um azul da paleta
PINK = "#5B8CFF"       # mantido por compatibilidade; agora e um azul da paleta
AMBER = SIGNAL


def gradient(colors=None):
    """Cria um gradiente padrao usado em botoes, cards e areas de destaque."""

    return ft.LinearGradient(
        begin=ft.Alignment(-1, -1),
        end=ft.Alignment(1, 1),
        colors=colors or [BRAND, "#1D48A6"],
    )


def soft_shadow(color=NAVY, opacity=0.35, blur=30, spread=0):
    """Cria uma sombra suave para elementos que precisam de profundidade."""

    return [
        ft.BoxShadow(
            blur_radius=blur,
            spread_radius=spread,
            color=ft.Colors.with_opacity(opacity, color),
            offset=ft.Offset(0, 14),
        )
    ]


def glass_bg(opacity=0.72):
    """Retorna o fundo dos cards."""

    return ft.Colors.with_opacity(opacity, PANEL)


def title_style(size=42):
    """Estilo padrao dos titulos principais."""

    return ft.TextStyle(
        size=size,
        weight=ft.FontWeight.W_800,
        color=WHITE,
        height=1.08,
    )


def body_style(size=16, color=MUTED):
    """Estilo padrao dos textos de paragrafo e descricoes."""

    return ft.TextStyle(size=size, color=color, height=1.55)
