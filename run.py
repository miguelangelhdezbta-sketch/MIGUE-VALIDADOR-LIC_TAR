import uvicorn
import asyncio
import sys

# Aseguramos la política Proactor ANTES de nada
if sys.platform == 'win32':
    asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=False) 
    # NOTA: Quita el reload=True, a veces el recargador automático de Uvicorn
    # causa conflictos con los subprocesos de Playwright.