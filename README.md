# BirdsAI 🐦🤖

¡Bienvenido a BirdsAI! Un bot de Discord que identifica aves en imágenes usando un modelo de Keras entrenado en Teachable Machine. Este proyecto está diseñado para estudiantes de programación que desean aprender a integrar modelos de Machine Learning en bots de Discord de manera sencilla y divertida.

---

## 🚀 Características
- Identificación automática de aves: Gorriones, Palomas, Patos, Loros y Pavos Reales.
- Respuestas con porcentaje de certeza y datos curiosos sobre cada especie.
- Integración fácil con modelos Keras exportados de Teachable Machine.
- Código abierto, ideal para aprender y modificar.

---

## 📦 Requisitos

### Python y entorno virtual
Este proyecto requiere **Python 3.10**. Se recomienda crear un entorno virtual:

```bash
py -3.10 -m venv venv
```

Activa el entorno virtual:
- En Windows (cmd):
   ```cmd
   venv\Scripts\activate
   ```
- En bash:
   ```bash
   source venv/Scripts/activate
   ```

### Dependencias
Instala las siguientes librerías con versiones específicas:

```bash
pip install tensorflow==2.9.3 pillow==10.0.0 numpy==1.24.4 discord python-dotenv
```

### Token de Discord y archivo .env
Para manejar el token de Discord de forma segura:
1. Instala `python-dotenv` (incluido arriba).
2. Crea un archivo llamado `.env` en la raíz del proyecto.
3. Dentro de `.env`, coloca tu token así:
    ```env
    DISCORD_TOKEN=tu_token_aqui
    ```
El script leerá automáticamente el token usando la librería dotenv.

---

## 🛠️ Instalación y configuración
1. **Clona el repositorio:**
   ```bash
   git clone https://github.com/tuusuario/BirdsAI.git
   cd BirdsAI
   ```
2. **Agrega tu modelo y etiquetas:**
   - Coloca `keras_model.h5` y `labels.txt` en la raíz del proyecto.
3. **Configura el token de Discord:**
   - Crea un archivo `discord_token.env` con el contenido:
     ```env
     DISCORD_TOKEN=tu_token_aqui
     ```
4. **Instala las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```
5. **Ejecuta el bot:**
   ```bash
   python main.py
   ```

---

## 📚 ¿Cómo funciona?
- Envía el comando `!start` para recibir instrucciones.
- Usa el comando `!bird` y adjunta una imagen de un ave.
- El bot analizará la imagen y responderá con la especie, certeza y datos curiosos.

---

## 🧑‍💻 Aprende e innova
Este proyecto es ideal para estudiantes que quieren:
- Aprender sobre integración de modelos Keras en aplicaciones reales.
- Explorar el uso de bots en Discord para proyectos de IA.
- Modificar y expandir el bot para nuevas especies o funcionalidades.

---

## 🤝 Contribuciones
¡Las contribuciones son bienvenidas! Si tienes ideas, mejoras o quieres agregar nuevas especies, abre un issue o haz un pull request.

---

## 📄 Licencia
Este proyecto está bajo la licencia MIT. Úsalo, modifícalo y compártelo libremente.

---

## 💡 Recursos útiles
- [Documentación de discord.py](https://discordpy.readthedocs.io/)
- [Keras: Guía oficial](https://keras.io/)
- [Teachable Machine](https://teachablemachine.withgoogle.com/)

---

## 🐦 ¡Diviértete aprendiendo IA con BirdsAI!
