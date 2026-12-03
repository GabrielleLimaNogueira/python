import flet as ft

def main(page: ft.Page):
    page.title = "App da Lele"
    page.window.width = 400
    page.window.height = 700

    titulo = ft.Text('Bem vindo ao meu app!', size=30,
                     weight=ft.FontWeight.BOLD,color=ft.Colors.PURPLE_400) 
    subtitulo = ft.Text('Este é o meu primeiro app', size=16)
    aviso = ft.Text('Feito com Python e Flet', color=ft.Colors.PINK_400, size=16)

    page.add(titulo, subtitulo, aviso)
ft.run(main)

  