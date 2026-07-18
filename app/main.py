from fastapi import FastAPI, File, UploadFile
import cv2
import numpy as np
from pyzbar.pyzbar import decode

# Importamos los validadores
from app.validators.baja_california.tarjeta_circulacion import ValidadorBC
from app.validators.Oaxaca.licencia import OaxacaLicenciaValidator
from app.validators.morelos.licencia import MorelosLicenciaValidator

app = FastAPI(title="Validador QR API")

# --- RUTA PARA BAJA CALIFORNIA ---
@app.post("/validar/bc/imagen")
async def validar_bc_imagen(file: UploadFile = File(...)):
    contenido = await file.read()
    nparr = np.frombuffer(contenido, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    objetos_detectados = decode(img)
    if not objetos_detectados: return {"error": "No se encontró QR"}
    
    url_qr = objetos_detectados[0].data.decode('utf-8')
    validador = ValidadorBC()
    return await validador.validar_tarjeta(url_qr)

# --- RUTA PARA OAXACA ---
@app.post("/validar/oaxaca/imagen")
async def validar_oaxaca_imagen(file: UploadFile = File(...)):
    contenido = await file.read()
    nparr = np.frombuffer(contenido, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    objetos_detectados = decode(img)
    if not objetos_detectados: return {"error": "No se encontró QR"}
    
    url_qr = objetos_detectados[0].data.decode('utf-8')
    validador = OaxacaLicenciaValidator()
    return await validador.validar_licencia(url_qr)

# --- RUTA PARA MORELOS --- #
@app.post("/validar/morelos/imagen")
async def validar_morelos_imagen(file: UploadFile = File(...)):
    contenido = await file.read()
    nparr = np.frombuffer(contenido, np.uint8)
    img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    objetos_detectados = decode(img)
    if not objetos_detectados: return {"error": "No se encontró QR"}
    
    url_qr = objetos_detectados[0].data.decode('utf-8')
    validador = MorelosLicenciaValidator()
    return await validador.validar_licencia(url_qr)