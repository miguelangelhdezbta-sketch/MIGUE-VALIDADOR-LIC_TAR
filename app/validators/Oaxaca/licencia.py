import asyncio
import re
from playwright.async_api import async_playwright
from typing import Optional, Dict, Any 

class OaxacaLicenciaValidator():
    
    def __init__(self):
        pass
    
    async def validar_licencia(self, url_qr: str) -> Optional[Dict[str, Any]]:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            
            try:
                await page.goto(url_qr, wait_until="networkidle") # Espera a que termine de cargar todo
                
                # Vamos a obtener todo el texto de la página y procesarlo aquí mismo.
                # Es más seguro que buscar selectores que quizás no existen.
                texto_pagina = await page.locator("body").inner_text()
                
                # Limpiamos el texto para encontrar los valores
                import re
                def buscar(patron):
                    match = re.search(patron, texto_pagina)
                    return match.group(1).strip() if match else "No encontrado"

                datos_licencia = {
                    "licencia": buscar(r"Licencia\s+([A-Z0-9]+)"),
                    "vencimiento": buscar(r"Vencimiento\s+(\d{2}/\d{2}/\d{4})"),
                    "curp": buscar(r"CURP\s+([A-Z0-9]+)"),
                    "folio_pvc": buscar(r"Folio PVC\s+([A-Z0-9]+)")
                }
                
                return datos_licencia

            except Exception as e:
                return {"error": f"Error de carga: {str(e)}"}
            finally:
                await browser.close()