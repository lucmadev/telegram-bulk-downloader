# 🤖 Telegram Bulk Downloader

Un bot de Telegram que permite recibir archivos, almacenarlos temporalmente y comprimirlos en un archivo ZIP para descargarlos fácilmente.  

Ideal para organizar y compartir varios archivos desde Telegram en un solo paquete.  

---

## 🚀 Características

- 📥 Guardar archivos enviados por el usuario (documentos, fotos, videos, audios).  
- 📃 Comando `/list` → lista los archivos guardados.  
- 📦 Comando `/zip` → comprime y devuelve todos los archivos en un ZIP.  
  - Permite un nombre custom: `/zip nombre.zip`  
- 🧹 Comando `/clear` → borra todos los archivos temporales del usuario.  
- 🧹 Limpieza automática → elimina archivos temporales que tengan más de **x minutos (configurable)** de antigüedad.  

---

## ⚙️ Instalación

1. Clonar el repositorio o copiar el código:  

```bash
   git clone https://github.com/tu-usuario/telegram-zip-bot.git
   cd telegram-bulk-downloader
```

2. Crear y activar un entorno virtual (opcional pero recomendado):

```bash
   python -m venv venv
   . venv/bin/activate # Linux
   . venv\Scripts\activate # Windows
```

3. Instalar las dependencias necesarias:

```bash
    pip install -r requirements.txt
```

## 🔑Configuracion

1. Crear un bot en Telegram con [@BotFather](https://t.me/BotFather) y obtener tu **API Token**.
2. Copiar el archivo .env.template a .env:

```bash
    cp .env.template .env
```

3. Colocar la API Key en el .env y configurar el tiempo del borrado de temp's

## Uso

Inicia el bot

```bash
    python ./bot.py
```

Ahora podés interactuar con tu bot en Telegram:

- /start → muestra ayuda.

Mandale archivos (documentos, fotos, videos, audios).

- /list → lista los archivos que subiste.

- /zip → genera un archivo zip con todos tus archivos y lo envía.

- /zip nombre.zip → genera un zip con nombre personalizado.

- /clear → elimina todos tus archivos temporales.

⚠️ Los archivos se guardan solo x minutos (configurable) si no los usás (limpieza automática).

### 🧹 Limpieza automática

El bot ejecuta un job cada 5 minutos que revisa las carpetas de cada usuario en temp/ y elimina aquellas que tengan más de x minutos (configurable) de antigüedad.

Esto evita que los archivos ocupen espacio innecesario.

## 🛠️ Dependencias

python-telegram-bot

python-dotenv

Python >=3.9

## Limitaciones

Por limitaciones propias de la API de Telegram, no permite al bot enviar un archivo con un peso mayor a **50 MB** en caso del gratuito, y **2 GB** con un API pagada.
