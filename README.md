# arka
arkapuerco

# Marcianitos 🚀🐷

Juego arcade en Python con Pygame.  
Controlas la nave R-Type, disparas a los cerditos y derrotas al jefe final.

---

## Mini Cheat Sheet Git

### 1. Inicializar repositorio (solo la primera vez)
```bash
git init
git add .
git commit -m "Subida inicial del juego"
git remote add origin https://github.com/tu_usuario/marcianitos.git
git branch -M main
git push -u origin main
2. Guardar cambios después
git add .
git commit -m "Descripción de lo que cambiaste"
git push origin main
3. Traer cambios del repositorio remoto
git pull origin main --allow-unrelated-histories
⚠️ Si Git abre un editor para merge:

Presiona Esc

Escribe :wq y Enter para guardar

4. Forzar push si Git no deja subir cambios
git push origin main --force
3️⃣ Notas
No subas archivos temporales de Python (__pycache__/) ni entornos virtuales (venv/)

Los recursos (assets/) deben subirse siempre: imágenes, sonidos, música

Cada commit debe tener un mensaje descriptivo
