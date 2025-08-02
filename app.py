import gradio as gr
import os

def scraper(url):
    return f"Scrapeando: {url} (ejemplo placeholder)"

iface = gr.Interface(
    fn=scraper,
    inputs=gr.Textbox(label="URL de Facebook Ads Library"),
    outputs=gr.Textbox(label="Resultado del scraping"),
    title="Facebook Ads Scraper",
    description="Ingresa la URL de una página de Facebook Ads Library para obtener información."
)

port = int(os.environ.get("PORT", 7860))
iface.launch(server_name="0.0.0.0", server_port=port)
