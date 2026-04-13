import flet as ft

def main(page: ft.Page):
    page.title = ('Temperature Converter')
    page.theme_mode = ft.ThemeMode.DARK
    page.window_width = 500
    page.window_height = 600
    page.window_resizable = True
    page.padding = 20





if __name__ == '__main__':
    ft.app(target=main)
