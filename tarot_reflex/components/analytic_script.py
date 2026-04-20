import reflex as rx
import os
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()
tag_id = os.getenv("GID", "G-XXXXXX")


# def analytic_script():
#     return rx.fragment(
#         rx.script(src=f"https://www.googletagmanager.com/gtag/js?id={tag_id}"),
#         rx.script(f"""
#             window.dataLayer = window.dataLayer || [];
#             function gtag(){{dataLayer.push(arguments);}}
#             gtag('js', new Date());

#             gtag('config', '{tag_id}', {{
#                 'send_page_view': true,
#                 'debug_mode': true
#             }});

#             function captureGA4Ids() {{
#                 gtag('get', '{tag_id}', 'session_id', (s_id) => {{
#                     if (s_id) {{
#                         gtag('get', '{tag_id}', 'client_id', (c_id) => {{
#                             gtag('set', 'user_properties', {{
#                                 'manual_client_id': c_id,
#                                 'manual_session_id': s_id
#                             }});
#                             gtag('event', 'ids_captured', {{
#                                 'debug_mode': true
#                             }});
#                         }}); // Fixed missing closing brace for client_id callback
#                     }} else {{
#                         setTimeout(captureGA4Ids, 500);
#                     }}
#                 }});
#             }}

#             captureGA4Ids();
#         """),
#     )


def analytic_script():
    return rx.fragment(
        
        
        rx.script(src=f"https://www.googletagmanager.com/gtag/js?id={tag_id}"),
        
        
        rx.script(f"""
            window.dataLayer = window.dataLayer || [];
            function gtag(){{dataLayer.push(arguments);}}
            
            gtag('js', new Date());
            
            gtag('config', '{tag_id}', {{
                'send_page_view': true,
                'debug_mode': true 
            }});

            function captureGA4Ids() {{
                gtag('get', '{tag_id}', 'session_id', (s_id) => {{
                    if (s_id) {{
                        gtag('get', '{tag_id}', 'client_id', (c_id) => {{
                            // 1. Set Client ID as User Property
                            gtag('set', 'user_properties', {{ 
                                'manual_client_id': c_id 
                            }});

                            // 2. Send Session ID as an Event Parameter
                            gtag('event', 'ids_captured', {{
                                'manual_session_id': s_id,
                                'debug_mode': true
                            }});
                        }});
                    }} else {{
                        setTimeout(captureGA4Ids, 500);
                    }}
                }});
            }}
            
            captureGA4Ids();
        """),
    )


async def yield_event(event_name: str):
    # Send event
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return rx.call_script(
        f"""
            gtag('event', '{event_name}', {{
                'timestamp': '{now}'
            }});
        """
    )
