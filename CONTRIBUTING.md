# Cómo trabajar con Git (guía para principiantes)

La idea es sencilla: **cada quien tiene su propia rama** y trabaja ahí. Cuando termina algo, lo sube y pide que se junte con `main` mediante un *pull request*. Así nadie le borra el trabajo a nadie.

| Integrante | Su rama |
|---|---|
| Brandon | `brandon` |
| Juan Pablo | `juan-pablo` |
| Sebas | `sebas` |
| Chris | `chris` |

> **Nadie edita archivos de otro sin avisar en el grupo.** Si necesitas un método que no existe en el archivo de otro compañero, pídeselo a él.

---

## 1. Solo la primera vez: clonar el repo

Clonar es descargar el proyecto a tu compu.

```bash
git clone https://github.com/jpxdevv/mini-reproductor-eddya.git
cd mini-reproductor-eddya
```

## 2. Cambiarte a tu rama

Cambia `tu-rama` por la tuya (`brandon`, `juan-pablo`, `sebas` o `chris`):

```bash
git checkout tu-rama
```

Para comprobar en qué rama estás (la tuya sale con `*`):

```bash
git branch
```

## 3. Antes de empezar a programar: traer lo nuevo de `main`

Así tienes lo que ya subieron los demás (por ejemplo, la clase `Cancion`):

```bash
git pull origin main
```

## 4. Guardar tus cambios (commit)

Un *commit* es una "foto" de tu avance. Haz uno cada vez que algo funcione.

```bash
git status                     # ver qué archivos cambiaste
git add playlist.py            # agregar TUS archivos (no uses "git add ." si tocaste algo ajeno)
git commit -m "Playlist: agregar y eliminar funcionando"
```

## 5. Subir tus cambios a GitHub (push)

```bash
git push origin tu-rama
```

## 6. Pedir que se junte con `main` (pull request)

1. Entra a https://github.com/jpxdevv/mini-reproductor-eddya
2. Te va a salir un botón verde **"Compare & pull request"**. Dale clic.
3. Verifica que diga **base: `main`** ← **compare: `tu-rama`**.
4. Escribe qué hiciste y, si cierra tu issue, pon `Closes #número`.
5. Dale a **"Create pull request"**.
6. Avisa en el grupo para que alguien lo revise y le dé **Merge**.

O con la terminal, si tienen `gh` instalado:

```bash
gh pr create --base main --head tu-rama --fill
```

---

## Problemas comunes

**"Your branch is behind"** o un error al hacer push → primero trae los cambios y luego vuelve a subir:

```bash
git pull origin tu-rama
git push origin tu-rama
```

**Conflicto (merge conflict)** → Git te marca en el archivo algo así:

```
<<<<<<< HEAD
tu versión
=======
la versión del otro
>>>>>>> main
```

Deja la versión correcta, borra las marcas `<<<<<<<`, `=======` y `>>>>>>>`, y luego:

```bash
git add archivo.py
git commit -m "Resolver conflicto"
```

Si el conflicto está en el archivo de otro compañero, **no lo resuelvas tú solo: avísale.**

**Rompí algo y quiero regresar al último commit** (ojo: esto borra lo que no hayas guardado en un commit):

```bash
git restore archivo.py
```
