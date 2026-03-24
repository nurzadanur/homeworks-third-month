import flet as ft

def app(page: ft.Page):
    page.title = "Flet App"
    page.theme_mode = ft.ThemeMode.LIGHT

    history = []

    def change_theme(e):
        page.theme_mode = ft.ThemeMode.DARK if page.theme_mode == ft.ThemeMode.LIGHT else ft.ThemeMode.LIGHT
        page.update()

    def say_hello(e):
        text = input_field.value.strip()
        if text:
            history.append(text)
            plain_text.value = "\n".join(history)
            input_field.value = ""
            input_field.label = "Введите что-нибудь"
            input_field.border_color = None
        else:
            input_field.label = "Не отправляйте пустую строку!"
            input_field.border_color = ft.colors.RED_900
        page.update()

    def delete_last(e):
        if history:
            history.pop()
            plain_text.value = "\n".join(history)
        else:
            plain_text.value = "История пуста!"
        page.update()

    input_field = ft.TextField(label="Введите что-нибудь", on_submit=say_hello)
    plain_text = ft.Text(value="")

    send_btn = ft.Button(content="Отправить", on_click=say_hello)
    delete_btn = ft.Button(content="Удалить последнее", on_click=delete_last)
    theme_btn = ft.Button(content="Сменить тему", on_click=change_theme)

    page.add(input_field, send_btn, delete_btn, plain_text, theme_btn)

ft.run(app, view=ft.AppView.WEB_BROWSER)