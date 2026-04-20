import reflex as rx

class DialogState(rx.State):
    show_dialog: bool = False

    def toggle_dialog(self):
        self.show_dialog = not self.show_dialog