import flet as ft

def main(page: ft.Page):
    page.title = "Счетчик кликов"
    page.theme = ft.Theme(color_scheme_seed="red")
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    counter = ft.Text(value="0", size=100)

    def button_click(e=None):
        counter.value = str(int(counter.value) + 1)
        page.update()

    btn = ft.ElevatedButton(text="Нажми меня", on_click=button_click)

    def on_key(e: ft.KeyboardEvent):
        if e.key == " ":
            button_click()

    page.on_keyboard_event = on_key
    page.add(counter, btn)

ft.app(target=main)
