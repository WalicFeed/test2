import flet as ft
from db import main_db


def main(page: ft.Page):
    page.theme_mode = ft.ThemeMode.LIGHT
    page.title = "Список покупок"

    thing_list = ft.Column()

    filter_type = "all"

    def add_task(e):
        thing = task_input.value.strip()
        if thing:
            task_id = main_db.add_thing(thing)
            thing_list.controls.append(view_task(task_id=task_id, task_text=thing, completed=0))
            task_input.value = ""
            load_tasks()


    task_input = ft.TextField(label="Введите покупку:",expand=True, on_submit=add_task)
    def load_tasks():
        thing_list.controls.clear()
        for task_id, task_text, completed in main_db.get_tasks(filter_type=filter_type):
            thing_list.controls.append(view_task(
                    task_id=task_id,
                    task_text=task_text,
                    completed=completed,
                )
            )

    def view_task(task_id, task_text, completed):
        checkbox = ft.Checkbox(
            value=bool(completed),
            on_change=lambda e: toggle_task(task_id=task_id, is_completed=e.control.value,))
        task_field = ft.TextField(read_only=True,value=task_text,expand=True,)
        def delete(e):
            delete_task(task_id)
        delete_button = ft.IconButton(icon=ft.Icons.DELETE,on_click=delete)
        return ft.Row([checkbox,task_field,delete_button]
        )

    def toggle_task(task_id, is_completed):
        main_db.toggle_task(task_id=task_id,is_completed=is_completed)
        load_tasks()

    def delete_task(task_id):
        main_db.delete_task(task_id)
        load_tasks()

    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_tasks()

    task_button = ft.IconButton(icon=ft.Icons.ADD,on_click=add_task,)

    send_thing = ft.Row([task_input,task_button])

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
    load_tasks()


if __name__ == "__main__":
    main_db.init_db()
    ft.run(main, view=ft.AppView.WEB_BROWSER)