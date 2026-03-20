import flet as ft


def app(page: ft.Page):
    page.theme_mode = ft.ThemeMode.LIGHT

    history = []

    def change_theme(_):
        if page.theme_mode == ft.ThemeMode.LIGHT:
            page.theme_mode = ft.ThemeMode.DARK
        else:
            page.theme_mode = ft.ThemeMode.LIGHT
        page.update()

    def say_hello(_):
        text = input_field.value.strip() if input_field.value else ""

        if text:
            history.append(text)
            plain_text.value = "\n".join(history)
            input_field.value = ""
            input_field.border_color = None
            input_field.label = "Введите что-нибудь"
        else:
            input_field.label = "Не отправляйте пустую строку!"
            input_field.border_color = ft.Colors.RED_900

        page.update()

    def delete_last(_):
        if history:
            history.pop()
            plain_text.value = "\n".join(history)
        else:
            plain_text.value = "История пуста!"

        page.update()

    input_field = ft.TextField(
        label="Введите что-нибудь",
        on_submit=say_hello
    )

    plain_text = ft.Text(value="")

    send_btn = ft.IconButton(icon=ft.icons.SEND, on_click=say_hello)
    delete_btn = ft.ElevatedButton("Удалить последнее", on_click=delete_last)
    theme_btn = ft.IconButton(icon=ft.icons.CHANGE_CIRCLE, on_click=change_theme)

    page.add(input_field, send_btn, delete_btn, plain_text, theme_btn)


ft.run(app, view=ft.AppView.WEB_BROWSER)