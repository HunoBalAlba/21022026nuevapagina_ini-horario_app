import reflex as rx

config = rx.Config(
    app_name="horario_app_1_10_25",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ]
)