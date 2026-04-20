import reflex as rx
import re

from typing import Any
from datetime import datetime

from tarot_reflex.database import record_schedule


class FormState(rx.State):
    @rx.event(background=True)
    async def handle_submit(self, data: dict[str, Any]):
        email = data.get("email", "").strip()

        if not email:
            yield rx.toast.warning("Please enter an email address.")
            return

        email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"

        if not re.match(email_regex, email):
            yield rx.toast.error("Invalid email format. Please check again.")
            return

        try:
            data["created_at"] = datetime.now().strftime("%A, %B %d %Y, %I:%M %p")
            await record_schedule(data=data)

            # Send event
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            yield rx.call_script(
                f"""
                    gtag('event', 'email_submit', {{
                        'timestamp': '{now}'
                    }});
                    """
            )


            yield rx.toast.success("Schedule recorded! We'll contact you soon.")

        except Exception as e:
            yield rx.toast.error(
                "Something went wrong with the database. Please try again."
            )
            print(f"Schedule Error: {e}")

    @rx.event(background=True)
    async def yield_book_schedule_inspect_event(self):
        # Send event
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        yield rx.call_script(
            f"""
                gtag('event', 'book_schedule_inspect', {{
                    'timestamp': '{now}'
                }});
                """
        )
