import argparse
import json
import sys
from pathlib import Path
from urllib import request, error


API_BASE = "https://pokeapi.co/api/v2/pokemon/"


def fetch_online(identifier: str) -> dict:
    url = f"{API_BASE}{identifier}"
    req = request.Request(url, headers={"User-Agent": "taller-apis/1.0"})
    try:
        with request.urlopen(req, timeout=20) as resp:
            charset = resp.headers.get_content_charset() or "utf-8"
            data = resp.read().decode(charset)
            return json.loads(data)
    except error.HTTPError as e:
        raise SystemExit(f"HTTPError {e.code}: {e.reason} for {url}")
    except error.URLError as e:
        raise SystemExit(f"URLError: {e.reason} (¿sin conexión?)")


def fetch_offline(path: Path) -> dict:
    if not path.exists():
        raise SystemExit(f"Archivo no encontrado: {path}")
    return json.loads(path.read_text(encoding="utf-8"))


def summarize_pokemon(payload: dict) -> dict:
    abilities = [a["ability"]["name"] for a in payload.get("abilities", [])]
    types = [t["type"]["name"] for t in payload.get("types", [])]
    return {
        "id": payload.get("id"),
        "name": payload.get("name"),
        "height": payload.get("height"),
        "weight": payload.get("weight"),
        "abilities": abilities,
        "types": types,
        "sprite": (
            payload.get("sprites", {}).get("front_default")
            if isinstance(payload.get("sprites"), dict)
            else None
        ),
    }


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Cliente sencillo para PokéAPI")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--id", type=int, help="ID numérico del Pokémon")
    group.add_argument("--name", type=str, help="Nombre del Pokémon (en inglés)")
    parser.add_argument(
        "--offline",
        type=Path,
        help="Ruta a un JSON de ejemplo para ejecutar sin internet",
    )
    parser.add_argument(
        "--save",
        type=Path,
        help="Guardar la respuesta cruda en esta ruta",
    )

    args = parser.parse_args(argv)

    if not args.id and not args.name and not args.offline:
        parser.error("indica --id, --name o usa --offline con un JSON de muestra")

    if args.offline:
        payload = fetch_offline(args.offline)
    else:
        identifier = args.name if args.name else str(args.id)
        payload = fetch_online(identifier)

    if args.save:
        args.save.parent.mkdir(parents=True, exist_ok=True)
        args.save.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    summary = summarize_pokemon(payload)
    print("Pokémon")
    print("- id:", summary["id"])
    print("- name:", summary["name"])
    print("- height:", summary["height"])
    print("- weight:", summary["weight"])
    print("- abilities:", ", ".join(summary["abilities"]) or "(ninguna)")
    print("- types:", ", ".join(summary["types"]) or "(ninguno)")
    if summary["sprite"]:
        print("- sprite:", summary["sprite"])

    return 0


if __name__ == "__main__":
    raise SystemExit(main())

