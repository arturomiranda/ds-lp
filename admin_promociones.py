#!/usr/bin/env python3
"""CLI local para administrar promociones.json (sin servidor, sin contraseña)."""

import json
import sys
import re
from pathlib import Path

JSON_PATH = Path(__file__).parent / "promociones.json"

BADGE_COLORS = ["bg-blue-600", "bg-green-600", "bg-amber-500", "bg-purple-600"]

CAMPOS = ["id", "badge", "badgeColor", "icon", "titulo", "descripcion", "cta", "link"]


def cargar():
    if not JSON_PATH.exists():
        return []
    with open(JSON_PATH, encoding="utf-8") as f:
        return json.load(f)


def guardar(promociones):
    for p in promociones:
        faltantes = [c for c in CAMPOS if c not in p]
        if faltantes:
            print(f"Error: la promoción '{p.get('id', '?')}' no tiene los campos: {faltantes}")
            sys.exit(1)
    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(promociones, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print(f"Guardado en {JSON_PATH}")


def slugify(texto):
    slug = texto.lower().strip()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = re.sub(r"[\s_]+", "-", slug)
    return slug


def listar():
    promociones = cargar()
    if not promociones:
        print("No hay promociones registradas.")
        return
    for i, p in enumerate(promociones, 1):
        print(f"{i}. [{p['id']}] {p['titulo']} — badge: {p['badge']} ({p['badgeColor']})")
        print(f"   {p['descripcion']}")
        print(f"   CTA: {p['cta']} -> {p['link']}")
        print()


def pedir(campo, actual=None, opciones=None):
    sufijo = f" [{actual}]" if actual else ""
    if opciones:
        print(f"   Opciones: {', '.join(opciones)}")
    while True:
        valor = input(f"{campo}{sufijo}: ").strip()
        if not valor and actual is not None:
            valor = actual
        if not valor:
            print("   Este campo es obligatorio.")
        elif opciones and valor not in opciones:
            print(f"   Valor no válido. Usa uno de: {', '.join(opciones)}")
        else:
            return valor


def agregar():
    promociones = cargar()
    print("-- Nueva promoción --")
    titulo = pedir("Título")
    id_sugerido = slugify(titulo)
    id_ = pedir("ID (slug único)", actual=id_sugerido)

    if any(p["id"] == id_ for p in promociones):
        print(f"Error: ya existe una promoción con id '{id_}'.")
        return

    badge = pedir("Badge (texto de la etiqueta, ej. SIN COSTO)")
    badge_color = pedir("Color del badge", actual="bg-blue-600", opciones=BADGE_COLORS)
    icon = pedir("Ícono (nombre de lucide, ej. gift)")
    descripcion = pedir("Descripción")
    cta = pedir("Texto del botón", actual="Solicitar información")
    link = pedir("Link del botón", actual="#contacto")

    nueva = {
        "id": id_,
        "badge": badge,
        "badgeColor": badge_color,
        "icon": icon,
        "titulo": titulo,
        "descripcion": descripcion,
        "cta": cta,
        "link": link,
    }

    promociones.append(nueva)
    guardar(promociones)


def editar():
    promociones = cargar()
    listar()
    if not promociones:
        return
    id_ = input("ID de la promoción a editar: ").strip()
    idx = next((i for i, p in enumerate(promociones) if p["id"] == id_), None)
    if idx is None:
        print(f"No se encontró una promoción con id '{id_}'.")
        return

    p = promociones[idx]
    print("Deja en blanco para conservar el valor actual.")
    p["titulo"] = pedir("Título", actual=p["titulo"])
    p["badge"] = pedir("Badge", actual=p["badge"])
    p["badgeColor"] = pedir("Color del badge", actual=p["badgeColor"], opciones=BADGE_COLORS)
    p["icon"] = pedir("Ícono", actual=p["icon"])
    p["descripcion"] = pedir("Descripción", actual=p["descripcion"])
    p["cta"] = pedir("Texto del botón", actual=p["cta"])
    p["link"] = pedir("Link", actual=p["link"])

    guardar(promociones)


def eliminar():
    promociones = cargar()
    listar()
    if not promociones:
        return
    id_ = input("ID de la promoción a eliminar: ").strip()
    idx = next((i for i, p in enumerate(promociones) if p["id"] == id_), None)
    if idx is None:
        print(f"No se encontró una promoción con id '{id_}'.")
        return

    confirmar = input(f"¿Eliminar '{promociones[idx]['titulo']}'? (s/N): ").strip().lower()
    if confirmar == "s":
        promociones.pop(idx)
        guardar(promociones)
    else:
        print("Cancelado.")


def menu():
    acciones = {
        "1": ("Listar promociones", listar),
        "2": ("Agregar promoción", agregar),
        "3": ("Editar promoción", editar),
        "4": ("Eliminar promoción", eliminar),
        "5": ("Salir", None),
    }
    while True:
        print("\n=== Administrar promociones.json ===")
        for k, (nombre, _) in acciones.items():
            print(f"{k}. {nombre}")
        opcion = input("Opción: ").strip()
        if opcion == "5":
            break
        accion = acciones.get(opcion)
        if not accion:
            print("Opción inválida.")
            continue
        accion[1]()


if __name__ == "__main__":
    menu()
