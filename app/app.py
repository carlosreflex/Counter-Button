import reflex as rx
from app.states.counter_state import CounterState


def index() -> rx.Component:
    """The main view of the counter app."""
    return rx.el.main(
        rx.el.div(
            rx.el.h1(
                "Modern Counter",
                class_name="text-4xl font-bold text-gray-800 tracking-tighter mb-6",
            ),
            rx.el.p(
                CounterState.count,
                class_name="text-7xl font-extrabold text-teal-600 mb-8 transition-colors duration-300",
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon("minus", class_name="h-5 w-5"),
                    on_click=CounterState.decrement,
                    class_name="px-8 py-4 bg-white text-gray-700 rounded-xl font-semibold shadow-sm border border-gray-200 hover:bg-gray-50 hover:shadow-md active:scale-95 transition-all duration-200 ease-in-out",
                ),
                rx.el.button(
                    rx.icon("rotate-cw", class_name="h-5 w-5"),
                    on_click=CounterState.reset_count,
                    class_name="px-8 py-4 bg-white text-gray-700 rounded-xl font-semibold shadow-sm border border-gray-200 hover:bg-gray-50 hover:shadow-md active:scale-95 transition-all duration-200 ease-in-out",
                ),
                rx.el.button(
                    rx.icon("plus", class_name="h-5 w-5"),
                    on_click=CounterState.increment,
                    class_name="px-8 py-4 bg-teal-500 text-white rounded-xl font-semibold shadow-md hover:bg-teal-600 hover:shadow-lg active:scale-95 transition-all duration-200 ease-in-out",
                ),
                class_name="flex items-center justify-center gap-4",
            ),
            class_name="flex flex-col items-center justify-center text-center p-8 bg-white/50 backdrop-blur-sm rounded-2xl shadow-lg border border-gray-100",
        ),
        class_name="font-['Raleway'] bg-gray-50 flex items-center justify-center min-h-screen",
    )


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Raleway:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index)