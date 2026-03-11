import flet as ft
from datetime import datetime

def app(page: ft.Page):

    plain_text = ft.Text()

    def say_hello(e):
        name = input_field.value

        if name and name.strip():

            now = datetime.now()
            time_string = now.strftime("%Y:%m:%d - %H:%M:%S")

            plain_text.value = f"{time_string} - Привет, {name}!"

            input_field.value = ""
            input_field.border_color = None

        else:
            input_field.label = "Не отправляйте пустую строку"
            input_field.border_color = ft.colors.RED_900

        page.update()

    input_field = ft.TextField(
        label="Введите имя",
        on_submit=say_hello
    )

    icon_button = ft.IconButton(
        icon=ft.Icons.SEND,
        on_click=say_hello
    )

    page.add(input_field, icon_button, plain_text)


ft.run(app, view=ft.AppView.WEB_BROWSER)