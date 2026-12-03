import flet as ft

def main(page: ft.Page):
    titulo = ft.Text("contador", size=50, weight=ft.FontWeight.BOLD)
    page.window.width = 400
    page.window.height = 700
    button_aumentar = ft.Button("aumentar +1")
    button_diminuir = ft.Button("diminuir -1")
    contador = ft.Text("0", size=40, weight=ft.FontWeight.BOLD)

    def aumentar(e):
        valor = int(contador.value)
        valor += 1
        contador.value = str(valor)
        page.update()

    def diminuir(e):
        valor = int(contador.value)
        valor -= 1
        contador.value = str(valor)
        page.update()

    def resetar(e):
        contador.value = "0"
        page.update()

    button_resetar = ft.Button("resetar", on_click=resetar)    
    button_aumentar.on_click = aumentar
    button_diminuir.on_click = diminuir

    page.add(titulo,button_aumentar,button_diminuir,button_resetar,contador)

ft.run(main)