import os
import zipfile
import logging
import shutil
import asyncio
import time
from dotenv import load_dotenv
from telegram import Update
from telegram.ext import (
    Application, CommandHandler, MessageHandler, filters, ContextTypes
)

# Edit the .env.template to .env and the data of API_KEY to your bot api key  

load_dotenv()

TOKEN = os.getenv('API_KEY')
TEMP_DIR = "temp"
os.makedirs(TEMP_DIR, exist_ok=True)

user_files = {}
logging.basicConfig(level=logging.INFO)

# Tiempo máximo de vida de temp (segundos) → ej: 15 min
MAX_TEMP_AGE = os.getenv('TEMP_TIME') * 60

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Mandame archivos (documentos, fotos, videos, audios).\n\n"
        "📦 /zip → comprimir todos los archivos\n"
        "📦 /zip nombre.zip → comprimir con nombre custom\n"
        "📃 /list → listar archivos guardados\n"
        "🧹 /clear → borrar archivos sin comprimir"
    )

async def save_file(file, user_dir, filename):
    """Descarga archivo de Telegram a disco"""
    file_path = os.path.join(user_dir, filename)
    await file.download_to_drive(file_path)
    return file_path

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    user_dir = os.path.join(TEMP_DIR, str(user_id))
    os.makedirs(user_dir, exist_ok=True)

    if user_id not in user_files:
        user_files[user_id] = []

    tasks = []
    file_name = None

    if update.message.document:
        doc = update.message.document
        file = await doc.get_file()
        file_name = doc.file_name
        tasks.append(save_file(file, user_dir, file_name))

    elif update.message.photo:
        photo = update.message.photo[-1]
        file = await photo.get_file()
        file_name = f"photo_{photo.file_id}.jpg"
        tasks.append(save_file(file, user_dir, file_name))

    elif update.message.video:
        video = update.message.video
        file = await video.get_file()
        file_name = video.file_name or f"video_{video.file_id}.mp4"
        tasks.append(save_file(file, user_dir, file_name))

    elif update.message.audio:
        audio = update.message.audio
        file = await audio.get_file()
        file_name = audio.file_name or f"audio_{audio.file_id}.mp3"
        tasks.append(save_file(file, user_dir, file_name))

    if tasks:
        results = await asyncio.gather(*tasks)
        user_files[user_id].extend(results)
        await update.message.reply_text(f"📥 Guardado: {file_name}")

async def create_zip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    args = context.args
    zip_name = args[0] if args else f"{user_id}_archivos.zip"

    if user_id not in user_files or not user_files[user_id]:
        await update.message.reply_text("⚠️ No tenés archivos cargados todavía.")
        return

    # 🔥 Sincronizar memoria con disco
    user_files[user_id] = [f for f in user_files[user_id] if os.path.exists(f)]

    if not user_files[user_id]:
        await update.message.reply_text("⚠️ Los archivos ya no existen en disco.")
        return

    zip_path = os.path.join(TEMP_DIR, zip_name)

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zipf:
        for file_path in user_files[user_id]:
            zipf.write(file_path, os.path.basename(file_path))

    await update.message.reply_document(document=open(zip_path, "rb"))

    # 🔥 Limpieza
    shutil.rmtree(os.path.join(TEMP_DIR, str(user_id)), ignore_errors=True)
    if os.path.exists(zip_path):
        os.remove(zip_path)
    user_files[user_id] = []

    await update.message.reply_text("✅ Archivos comprimidos, enviados y limpiados.")

async def clear_files(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Comando manual para limpiar archivos del usuario"""
    user_id = update.message.from_user.id
    shutil.rmtree(os.path.join(TEMP_DIR, str(user_id)), ignore_errors=True)
    user_files[user_id] = []
    await update.message.reply_text("🧹 Se borraron todos tus archivos temporales.")

async def list_files(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Lista los archivos guardados del usuario"""
    user_id = update.message.from_user.id

    if user_id not in user_files or not user_files[user_id]:
        await update.message.reply_text("📃 No tenés archivos guardados.")
        return

    # Filtrar archivos inexistentes
    user_files[user_id] = [f for f in user_files[user_id] if os.path.exists(f)]

    if not user_files[user_id]:
        await update.message.reply_text("📃 No tenés archivos guardados (los temp ya no existen).")
        return

    file_list = "\n".join([f"• {os.path.basename(f)}" for f in user_files[user_id]])
    await update.message.reply_text(f"📃 Archivos guardados:\n{file_list}")

async def cleanup_temp(context: ContextTypes.DEFAULT_TYPE):
    """Job automático que borra carpetas viejas y limpia memoria"""
    now = time.time()
    for user_id in list(user_files.keys()):
        user_dir = os.path.join(TEMP_DIR, str(user_id))
        if os.path.exists(user_dir):
            age = now - os.path.getmtime(user_dir)
            if age > MAX_TEMP_AGE:
                logging.info(f"🧹 Limpiando carpeta vieja: {user_dir}")
                shutil.rmtree(user_dir, ignore_errors=True)
                user_files[user_id] = []
        else:
            user_files[user_id] = []  # si la carpeta ya no existe → limpiar memoria

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("zip", create_zip))
    app.add_handler(CommandHandler("clear", clear_files))
    app.add_handler(CommandHandler("list", list_files))
    app.add_handler(MessageHandler(
        filters.Document.ALL | filters.PHOTO | filters.VIDEO | filters.AUDIO,
        handle_message
    ))

    # 🔥 Job: cada 5 min ejecuta cleanup
    app.job_queue.run_repeating(cleanup_temp, interval=300, first=60)

    app.run_polling()

if __name__ == "__main__":
    main()