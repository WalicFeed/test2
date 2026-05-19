import flet as ft
from db import main_db


def main(page: ft.Page):
    page.theme_mode = ft.ThemeMode.LIGHT
    page.title = "Список покупок"

    thing_list = ft.Column()

    filter_type = "all"

    def add_thing(e):
        thing = thing_input.value.strip()
        if thing:
            thing_id = main_db.add_thing(thing)
            thing_list.controls.append(view_thing(thing_id=thing_id, thing_text=thing, completed=0))
            thing_input.value = ""
            load_things()


    thing_input = ft.TextField(label="Введите покупку:",expand=True, on_submit=add_thing)
    def load_things():
        thing_list.controls.clear()
        for thing_id, thing_text, completed in main_db.get_things(filter_type=filter_type):
            thing_list.controls.append(view_thing(
                    thing_id=thing_id,
                    thing_text=thing_text,
                    completed=completed,
                )
            )

    def view_thing(thing_id, thing_text, completed):
        checkbox = ft.Checkbox(
            value=bool(completed),
            on_change=lambda e: toggle_thing(thing_id=thing_id, is_completed=e.control.value,))
        thing_field = ft.TextField(read_only=True,value=thing_text,expand=True)
        def delete(e):
            main_db.delete_thing(thing_id)
        delete_button = ft.IconButton(icon=ft.Icons.DELETE,on_click=delete)
        return ft.Row([checkbox,thing_field,delete_button]
        )

    def toggle_thing(thing_id, is_completed):
        main_db.toggle_thing(thing_id=thing_id,is_completed=is_completed)
        load_things()

    def delete_thing(thing_id):
        main_db.delete_thing(thing_id)
        load_things()

    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_things()

    thing_button = ft.IconButton(icon=ft.Icons.ADD,on_click=add_thing,)

    send_thing = ft.Row([thing_input,thing_button])

    filter_buttons = ft.Row(
        [
            ft.Button(
                "Все",
                on_click=lambda e: set_filter("all"),
                icon=ft.Icons.ALL_INBOX,
            ),
            ft.Button(
                "Купить",
                on_click=lambda e: set_filter("uncompleted"),
                icon=ft.Icons.WATCH,
            ),
            ft.Button(
                "Куплено",
                on_click=lambda e: set_filter("completed"),
                icon=ft.Icons.CHECK_BOX,
            ),
        ],
        alignment=ft.MainAxisAlignment.SPACE_AROUND,
    )

    page.add(send_thing,filter_buttons,thing_list)
    load_things()


if __name__ == "__main__":
    main_db.init_db()
    ft.run(main, view=ft.AppView.WEB_BROWSER)