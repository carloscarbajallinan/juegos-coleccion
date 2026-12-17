import os
import shutil
import zipfile

src_dir = r"C:\Users\LENOVO\Documents\Carlitos\IA\Antigravity\Creative-Web-Prototyper\prototypes\winnie_pooh_gift"
dest_pkg = os.path.join(src_dir, "paquete_compartir")
os.makedirs(dest_pkg, exist_ok=True)

# 1. Copiar ejecutable
exe_src = os.path.join(src_dir, "dist", "Winnie_Pooh_Para_Ti.exe")
exe_dest = os.path.join(dest_pkg, "Winnie_Pooh_Para_Ti.exe")
if os.path.exists(exe_src):
    shutil.copy2(exe_src, exe_dest)
    print(f"Ejecutable copiado: {os.path.getsize(exe_dest) / (1024*1024):.2f} MB")

# 2. Crear ZIP del ejecutable
zip_exe = os.path.join(dest_pkg, "Winnie_Pooh_Para_Ti_Portable.zip")
with zipfile.ZipFile(zip_exe, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.write(exe_dest, arcname="Winnie_Pooh_Para_Ti.exe")
print(f"ZIP del ejecutable creado: {os.path.getsize(zip_exe) / (1024*1024):.2f} MB")

# 3. Crear ZIP del código fuente completo (incluye assets, sonidos, etc.)
zip_src = os.path.join(dest_pkg, "Codigo_Fuente_Winnie_Pooh.zip")
with zipfile.ZipFile(zip_src, "w", zipfile.ZIP_DEFLATED) as zf:
    for root, dirs, files in os.walk(src_dir):
        # omitir carpetas pesadas
        norm_root = root.replace("\\", "/")
        if any(x in norm_root for x in ["/dist", "/build", "/.git", "/paquete_compartir", "/__pycache__", "/scratch"]):
            continue
        for f in files:
            full_p = os.path.join(root, f)
            rel_p = os.path.relpath(full_p, src_dir)
            zf.write(full_p, arcname=rel_p)
print(f"ZIP del código fuente creado: {os.path.getsize(zip_src) / (1024*1024):.2f} MB")

# 4. Crear archivo de Instrucciones y Guía
txt_path = os.path.join(dest_pkg, "LEEME_E_INSTRUCCIONES.txt")
with open(txt_path, "w", encoding="utf-8") as f:
    f.write("""========================================================================
🍯 WINNIE THE POOH & SUS AMIGOS — EL LIBRO DE LOS CIEN ACRES 🍯
========================================================================

¡Bienvenido! Este programa es una experiencia interactiva ilustrada
inspirada en los libros clásicos de Winnie the Pooh y sus amigos.

------------------------------------------------------------------------
🚀 CÓMO ABRIR EL PROGRAMA EN WINDOWS:
------------------------------------------------------------------------
1. Haz doble clic en el archivo "Winnie_Pooh_Para_Ti.exe".
   (O descomprime "Winnie_Pooh_Para_Ti_Portable.zip" y ábrelo).
2. ¡Listo! No requiere instalar Python ni ningún componente adicional.
   Funciona 100% desconectado a internet.

------------------------------------------------------------------------
✨ FUNCIONES PRINCIPALES:
------------------------------------------------------------------------
🎁 1. LA CAJA DE REGALO:
   - Al iniciar verás una caja de regalo con lazo satinado.
   - Haz clic sobre la caja para desatar el lazo con sonido mágico y
     revelar a Winnie the Pooh y el libro abierto.

🐾 2. POSES Y PERSONAJES INTERACTIVOS:
   - En la barra superior puedes alternar entre los 7 personajes:
     Winnie the Pooh, Piglet, Igor, Tigger, Christopher Robin, Conejo y Búho.
   - ¡Haz clic directamente sobre el dibujo o en "Cambiar Pose"!
     Cada personaje tiene de 4 a 6 poses auténticas ilustradas a mano.

⚖️ 3. MODO ESTUDIO DE DERECHO (PERÚ):
   - Haz clic en el botón "⚖️ Modo Estudio (Derecho) 📖".
   - Activa automáticamente música lofi de piano de concentración y
     coloca a Pooh en el escritorio a tu lado, dándote consejos
     filosóficos y de empatía humana especialmente pensados para el
     estudio de las leyes en Perú.

🎶 4. SELECTOR DE MÚSICA INSTRUMENTAL:
   - Puedes alternar entre 3 melodías relajantes en cualquier momento:
     * 🎵 Caja de Música Clásica de Pooh (Celesta)
     * ☕ Lofi Piano de Estudio (Concentración)
     * 🍃 Campanillas Celestes (Relajación profunda)

🖼️ 5. FONDOS DE ESCENARIOS DEL BOSQUE:
   - Cambia el paisaje cuando quieras: La Casa de Pooh ('Mr Sanders'),
     El Puente de Piedra, El Tronco en el Arroyo, El Gran Bosque,
     El Prado del Sol Naciente o El Rincón de la Miel.

💌 6. CARTA SECRETA:
   - Toca el botón "Carta Secreta 🍯" en la esquina superior para leer
     una dedicatoria especial.

------------------------------------------------------------------------
¡Que lo disfrutes mucho! ❤️
========================================================================
""")
print(f"Archivo de instrucciones creado: {txt_path}")
