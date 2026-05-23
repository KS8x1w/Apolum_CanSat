# @title
import requests
import ipywidgets as widgets
from IPython.display import display

url_reset = "https://your-ngrok-url.ngrok-free.app" + "/reset"
headers = {"x-api-key": "YOUR_API_KEY"}

def reset_db():
    r = requests.post(url_reset, headers=headers)

    if r.status_code == 200:
        print("[+] RESET OK:", r.json())
    else:
        print("[!] ERROR:", r.text)


button = widgets.Button(
    description="RESET DB",
    button_style="danger"
)

button.on_click(lambda x: reset_db())
display(button)
