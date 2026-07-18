import re
from typing import Optional, Dict, Any
from playwright.async_api import async_playwright

class MorelosLicenciaValidator:
    async def validar_licencia(self, url_qr: str) -> Optional[Dict[str, Any]]:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            try:
                await page.goto(url_qr, wait_until="networkidle")
                
                # Extraemos el texto completo para el resto de campos
                texto_completo = await page.evaluate("document.body.innerText")

                # 1. Extracción blindada del Nombre (usando el div.backBeige que encontraste)
                try:
                    # Buscamos el elemento <p> que está dentro del div con la clase 'backBeige'
                    nombre_element = page.locator("div.backBeige p").first
                    nombre = await nombre_element.inner_text()
                    nombre = nombre.strip()
                except:
                    nombre = "No encontrado"
                
                # Función para extraer otros campos mediante etiquetas
                def buscar_valor(etiqueta):
                    patron = f"{etiqueta}\\s*(.*)"
                    match = re.search(patron, texto_completo, re.IGNORECASE)
                    return match.group(1).strip() if match else "No encontrado"

                return {
                    "nombre": nombre,
                    "licencia_no": buscar_valor("Licencia No\\."),
                    "tipo": buscar_valor("TIPO"),
                    "rfc": buscar_valor("RFC"),
                    "vencimiento": buscar_valor("Vencimiento"),
                    "direccion": buscar_valor("Dirección"),
                    "donador_organos": buscar_valor("Donador de órganos"),
                    "grupo_sanguineo": buscar_valor("Grupo sanguíneo"),
                    "fecha_nacimiento": buscar_valor("Fecha de nacimiento"),
                    "genero": buscar_valor("Género")
                }
            except Exception as e:
                return {"error": f"Error al procesar: {str(e)}"}
            finally:
                await browser.close()