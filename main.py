# BirdsAI Bot 🐦🤖
# =================
# Este script implementa un bot de Discord que identifica aves en imágenes usando un modelo de Keras entrenado en Teachable Machine.
# Está pensado para estudiantes que quieren aprender a integrar modelos de Machine Learning en bots de Discord.
#
# ¿Qué hace este bot?
# - Recibe imágenes de aves por Discord.
# - Usa un modelo de Keras para predecir la especie (Gorrion, Paloma, Pato, Loro, Pavo Real).
# - Devuelve el nombre del ave, el porcentaje de certeza y datos curiosos sobre la especie.
# - Ejemplo de integración de IA en aplicaciones reales.
#
# El código está comentado paso a paso para facilitar el aprendizaje.

import discord
from discord.ext import commands
from tensorflow.keras.models import load_model
from PIL import Image, ImageOps
import numpy as np
from dotenv import load_dotenv  # Permite cargar variables de entorno desde un archivo .env
import os  # Usado para acceder a variables de entorno
from dotenv import load_dotenv
import os

# -----------------
# === CONFIGURACIÓN DEL BOT ===
# Carga el token de Discord desde el archivo .env (nunca lo pongas directamente en el código por seguridad).
load_dotenv("discord_token.env")
TOKEN = os.getenv("DISCORD_TOKEN")  # Variable de entorno con el token del bot
# Ruta al modelo Keras exportado desde Teachable Machine
MODEL_PATH = "keras_model.h5"
# Ruta al archivo de etiquetas (clases que reconoce el modelo)
LABELS_PATH = "labels.txt"


# === CARGA DEL MODELO Y ETIQUETAS ===
# Carga el modelo Keras previamente entrenado. 'compile=False' porque solo se usa para inferencia.
model = load_model(MODEL_PATH, compile=False)

# Carga las etiquetas de las clases desde el archivo. Cada línea tiene el formato '0 Gorrion', '1 Paloma', etc.
# Se extrae solo el nombre de la clase (después del primer espacio).
with open(LABELS_PATH, "r", encoding="utf-8") as f:
    class_names = [line.strip().split(" ", 1)[1] for line in f.readlines()]

## Diccionario con información adicional de cada ave
# Este diccionario se usa para mostrar datos curiosos y educativos junto con la predicción.
bird_info = {
    "Gorrion": {
        "dieta": "Semillas e insectos pequeños",
        "habitat": "Ciudades, parques y zonas rurales",
        "dato": "Los gorriones son aves muy sociables y viven en grandes grupos."
    },
    "Paloma": {
        "dieta": "Semillas y granos",
        "habitat": "Ciudades, plazas y zonas urbanas",
        "dato": "Las palomas pueden reconocer su reflejo en un espejo."
    },
    "Pato": {
        "dieta": "Plantas acuáticas, insectos y pequeños peces",
        "habitat": "Lagos, ríos y humedales",
        "dato": "Los patos tienen plumas impermeables gracias a un aceite especial."
    },
    "Loro": {
        "dieta": "Frutas, semillas y nueces",
        "habitat": "Selvas tropicales",
        "dato": "Los loros son capaces de imitar la voz humana."
    },
    "Pavo Real": {
        "dieta": "Insectos, plantas y pequeños reptiles",
        "habitat": "Bosques y áreas abiertas del sur de Asia",
        "dato": "El macho despliega su cola para atraer a la hembra."
    }
}

# -----------------
# FUNCIONES AUXILIARES
# -----------------
def predict_bird(image_path):
    """
    Procesa una imagen y devuelve el ave más probable con su certeza.
    Paso a paso:
    1. Abre la imagen y la convierte a RGB (3 canales de color).
    2. Redimensiona la imagen a 224x224 píxeles (tamaño esperado por el modelo).
    3. Convierte la imagen a un array NumPy y normaliza los valores entre -1 y 1.
    4. Expande las dimensiones para crear un batch de tamaño 1.
    5. Realiza la predicción con el modelo Keras.
    6. Obtiene el índice de la clase con mayor probabilidad.
    7. Devuelve el nombre de la clase y el porcentaje de certeza.
    """
    # 1. Abrir y convertir imagen
    image = Image.open(image_path).convert("RGB")
    # 2. Redimensionar
    image = ImageOps.fit(image, (224, 224), Image.Resampling.LANCZOS)
    # 3. Convertir a array y normalizar
    image_array = np.asarray(image)
    normalized = (image_array.astype(np.float32) / 127.5) - 1
    # 4. Expandir dimensiones (batch de 1)
    data = np.expand_dims(normalized, axis=0)
    # 5. Predicción
    prediction = model.predict(data)
    # 6. Índice de clase más probable
    index = np.argmax(prediction)
    class_name = class_names[index]
    confidence = prediction[0][index]
    # 7. Retornar resultado
    return class_name, confidence

# -----------------
# CONFIGURACIÓN DE DISCORD
# -----------------

# === CONFIGURACIÓN DE DISCORD ===
# Los 'intents' permiten al bot acceder a ciertos eventos y datos en Discord.
# 'message_content' es necesario para leer el contenido de los mensajes.
intents = discord.Intents.default()
intents.message_content = True
# Se crea el bot con el prefijo '!' para los comandos.
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    # Este evento se ejecuta cuando el bot se conecta exitosamente a Discord.
    print(f"✅ Bot {bot.user} está en línea y listo para recibir comandos.")

@bot.command()
async def start(ctx):
    """
    Comando de bienvenida: explica cómo funciona el bot y qué especies reconoce.
    """
    mensaje = (
        "👋 ¡Hola! Soy **Birds AI** 🐦\n"
        "Puedes enviarme una imagen de un pájaro y te diré cuál es usando IA.\n"
        "Reconozco: **Gorrion, Paloma, Pato, Loro y Pavo Real**.\n"
        "Solo tienes que escribir `!bird` y adjuntar la imagen.\n"
        "¿Quieres saber cómo funciona? ¡Explora el código y aprende!"
    )
    await ctx.send(mensaje)

@bot.command()
async def bird(ctx):
    """
    Recibe una imagen adjunta y devuelve el resultado del modelo de IA.
    Paso a paso:
    1. Verifica que el usuario haya adjuntado una imagen.
    2. Valida que el formato sea JPG o PNG.
    3. Descarga la imagen temporalmente.
    4. Llama a la función de predicción.
    5. Busca información adicional sobre el ave.
    6. Envía la respuesta al usuario con todos los datos.
    """
    # 1. Verificar que haya imagen adjunta
    if not ctx.message.attachments:
        await ctx.send("⚠️ Por favor, adjunta una imagen de un pájaro.")
        return

    attachment = ctx.message.attachments[0]

    # 2. Validar formato de imagen
    if not any(attachment.filename.lower().endswith(ext) for ext in [".jpg", ".jpeg", ".png"]):
        await ctx.send("⚠️ Formato no válido. Usa JPG o PNG.")
        return

    # 3. Descargar imagen temporalmente
    image_path = f"temp_{attachment.filename}"
    await attachment.save(image_path)

    try:
        # 4. Predecir con el modelo de IA
        bird, confidence = predict_bird(image_path)
        confidence_percent = round(confidence * 100, 2)

        # 5. Obtener información adicional del ave
        info = bird_info.get(bird, {
            "dieta": "Desconocida",
            "habitat": "Desconocido",
            "dato": "No hay información disponible."
        })

        # 6. Construir y enviar la respuesta
        respuesta = (
            f"📸 He analizado tu imagen...\n"
            f"➡️ Parece ser un **{bird}** con **{confidence_percent}%** de certeza.\n\n"
            f"🥗 Dieta: {info['dieta']}\n"
            f"🌍 Hábitat: {info['habitat']}\n"
            f"💡 Dato curioso: {info['dato']}"
        )
        await ctx.send(respuesta)

    except Exception as e:
        # Si ocurre un error, se informa al usuario y se imprime el error en consola para depuración.
        await ctx.send("❌ Ocurrió un error al procesar la imagen.")
        print("Error:", e)

# -----------------
# INICIAR BOT
# -----------------
# === INICIAR EL BOT ===
# Antes de iniciar, verifica que el token esté presente en el archivo .env
if not TOKEN:
    print("❌ ERROR: No se encontró el token de Discord en el archivo .env. Asegúrate de que la variable DISCORD_TOKEN esté definida.")
    exit(1)
# Inicia el bot y conecta con Discord
bot.run(TOKEN)
