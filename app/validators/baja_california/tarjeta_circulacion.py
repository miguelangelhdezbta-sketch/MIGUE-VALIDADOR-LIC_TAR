import re
from playwright.async_api import async_playwright

class ValidadorBC():
    async def validar_tarjeta(self, url_qr: str):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            try:
                await page.goto(url_qr, wait_until="networkidle")
                panel_texto = await page.locator(".panel-body").inner_text()
                
                def extraer_con_regex(etiqueta, texto):
                    patron = f"{etiqueta}.*?\n(.*?)(?:\n|$)"
                    match = re.search(patron, texto, re.IGNORECASE)
                    return match.group(1).strip() if match else "No encontrado"

                return {
                    "placas": extraer_con_regex("PLACAS NÚMERO", panel_texto),
                    "serie": extraer_con_regex("SERIE", panel_texto),
                    "procedencia": extraer_con_regex("PROCEDENCIA", panel_texto),
                    "modelo": extraer_con_regex("MODELO", panel_texto),
                    "marca": extraer_con_regex("MARCA", panel_texto),
                    "clase": extraer_con_regex("CLASE", panel_texto),
                    "vigencia": extraer_con_regex("Hasta el", panel_texto)
                }
            except Exception as e:
                return {"error": f"Error: {str(e)}"}
            finally:
                await browser.close()