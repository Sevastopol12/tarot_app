import reflex as rx


class PageNavState(rx.State):
    base_path: set[str] = {"Home"}

    @rx.var
    def get_current_path(self) -> list[str]:
        return self.router.page.path.split("/")

    @rx.event(background=True)
    async def reroute(self):
        yield
