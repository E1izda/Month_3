import flet as ft

def main(page: ft.Page):
    page.title = 'Моё первое приложение!'
    page.theme_mode = ft.ThemeMode.LIGHT

    greeting_text = ft.Text(value="Hello world!")

    greeting_history = []
    history_text = ft.Text("История приветствий:")

    show_history = [True]
 

    def on_button_click(_):
        name = name_input.value.strip()
        # print(name)

        if name:
            greeting_text.value = f"Hello {name}!"
            # print(greeting_text)
            name_input.value = ''

            greeting_history.append(f'{name}')
            history_text.value = "История приветствий:\n" + "\n".join(greeting_history)
        else:
            greeting_text.value = "Пожалуйста, введите имя!"

        page.update()


    def clear_history_click(_):
        greeting_history.clear()
        history_text.value = "История приветствий:"
        page.update()

    def change_theme(_):
        if page.theme_mode == ft.ThemeMode.LIGHT:
            page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode = ft.ThemeMode.LIGHT
        page.update()

    def hide_history(_):
        show_history[0] = not show_history[0]
        history_text.visible = show_history[0]
        toggle_history_button.text = "Скрыть историю" if show_history[0] else "Показать историю"
        page.update()

    name_input = ft.TextField(label="Введите имя", on_submit=on_button_click)
    name_button = ft.ElevatedButton(text='SEND', on_click=on_button_click)
    clear_history_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history_click, tooltip='Очистить историю')
    theme_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_6, on_click=change_theme, tooltip='Сменить тему')
    toggle_history_button = ft.ElevatedButton(text="Скрыть историю", on_click=hide_history)

    page.add(
        greeting_text,
        name_input,
        name_button,
        clear_history_button,
        theme_button,
        toggle_history_button,
        history_text
    )

ft.app(target=main)
