"""Valida la distribución y ejecuta el ejemplo sin leer la ficha privada."""

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
from prepare import ROLES, ROOT, prepare


def require(condition: bool, detail: str) -> None:
    if not condition:
        raise SystemExit(detail)


def check_docs() -> None:
    profiles = set((ROOT / "agents").glob("*/SOUL.md"))
    expected = {ROOT / "agents" / role / "SOUL.md" for role in ROLES}
    require(profiles == expected, "Falta un perfil o hay un rol sin registrar.")
    for profile in profiles:
        text = profile.read_text(encoding="utf-8")
        for heading in ("## How I work", "## Qué devuelvo", "## Never"):
            require(heading in text, f"Falta {heading} en {profile.name}")
    for path in ROOT.rglob("*.md"):
        relative = path.relative_to(ROOT)
        if relative.parts[0] not in {"agents", "docs", "templates", ".github", "examples"} and len(relative.parts) > 1:
            continue
        if path.name.endswith(".local.md") or "build" in relative.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for link in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
            if link.startswith(("https://", "#")):
                continue
            target = (path.parent / link.split("#")[0]).resolve()
            require(target.is_relative_to(ROOT) and target.exists(), f"Enlace roto en {relative}: {link}")
    print("Perfiles y enlaces locales correctos.", flush=True)


def check_prepare() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        demo = Path(tmp).resolve()
        shutil.copytree(ROOT / "agents", demo / "agents")
        try:
            prepare(demo)
        except ValueError:
            pass
        else:
            raise SystemExit("Se esperaba un aviso por falta de ficha.")
        context = "Proyecto ficticio de comprobación"
        (demo / "PROJECT.local.md").write_text(context, encoding="utf-8")
        files = prepare(demo)
        require(len(files) == len(ROLES), "Número de perfiles incorrecto.")
        for path in files:
            original = demo / path.relative_to(demo / "build")
            content = path.read_text(encoding="utf-8")
            require(content.startswith(original.read_text(encoding="utf-8").strip()), "Perfil alterado.")
            require(content.strip().endswith(context), "Falta el contexto local.")
    print("Personalización de los ocho perfiles correcta.", flush=True)


if __name__ == "__main__":
    check_docs()
    check_prepare()
    subprocess.run(
        [sys.executable, "-B", "-m", "unittest", "discover", "-s", "tests", "-v"],
        cwd=ROOT / "examples" / "talleres",
        check=True,
    )
