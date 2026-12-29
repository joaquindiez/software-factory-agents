"""Combina los perfiles con la ficha privada del proyecto. Sin red ni dependencias."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ROLES = ("lead", "pm", "ux", "programmer", "security", "reviewer", "triage", "guardian")


def prepare(root: Path) -> list[Path]:
    source = root / "PROJECT.local.md"
    if not source.is_file():
        raise ValueError("Copia PROJECT.example.md a PROJECT.local.md y personalízalo.")
    context = source.read_text(encoding="utf-8").strip()
    if not context:
        raise ValueError("La ficha del proyecto está vacía.")
    files = {}
    for role in ROLES:
        relative = Path("agents", role, "SOUL.md")
        profile = (root / relative).read_text(encoding="utf-8").strip()
        target = root / "build" / relative
        if target.resolve() != target.absolute():
            raise ValueError("El destino de salida no admite enlaces simbólicos.")
        files[target] = f"{profile}\n\n---\n\n{context}\n"
    for target, content in files.items():
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
    return list(files)


if __name__ == "__main__":
    try:
        for output in prepare(ROOT):
            print(output.relative_to(ROOT))
    except (ValueError, OSError) as exc:
        raise SystemExit(str(exc)) from exc
