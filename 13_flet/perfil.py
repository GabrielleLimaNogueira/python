#criar o flet

import flet as ft
# função que cria a tela
def main(page: ft.page):
    page.title = "Inscrições"
 # largura da janela
    page.window.width = 400
    # Altura da janela
    page.window.height = 700

    cartao = ft.Container(
        content=ft.Column([
            ft.Text("Fulano de Tal", size=22, weight=ft.FontWeight.BOLD),
            ft.Text("DESENVOLVIMENTO DE SISTEMAS"),
            ft.Row([ft.Icon(ft.Icons.EMAIL), ft.Text("fulaninhodetaljojotodynho@gmail.com")]),
            ft.Row([ft.Icon(ft.Icons.PHONE), ft.Text("61 5555-2222")]),
        ]),
        bgcolor=ft.Colors.BLUE_900,
        padding=20,
        border_radius=10,
    )
    page.add(cartao)
ft.run(main)