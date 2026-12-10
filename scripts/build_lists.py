#!/usr/bin/env python3
"""Build Keenetic import lists offline using only the Python standard library."""

import argparse
import ipaddress
import json
from pathlib import Path, PurePosixPath
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
DOMAIN = re.compile(r"(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}\Z")
BEGIN = "<!-- BEGIN GENERATED LISTS -->"
END = "<!-- END GENERATED LISTS -->"


def read_domains(path):
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or not text.endswith("\n"):
        raise ValueError(f"{path}: список пуст или нет завершающего перевода строки")
    if len(set(lines)) != len(lines):
        raise ValueError(f"{path}: повтор домена")
    for domain in lines:
        if len(domain) > 253 or not DOMAIN.fullmatch(domain):
            raise ValueError(f"{path}: неверный домен {domain!r}")
    if lines != sorted(lines):
        raise ValueError(f"{path}: домены должны быть отсортированы")
    return set(lines)


def safe_path(value, prefix):
    path = PurePosixPath(value)
    if path.is_absolute() or ".." in path.parts or path.as_posix() != value:
        raise ValueError(f"Неверный путь: {value}")
    if not value.startswith(prefix) or path.suffix != ".txt":
        raise ValueError(f"Ожидался файл {prefix}*.txt: {value}")
    return value


def quarantine_domains(root):
    records = json.loads((root / "quarantine/records.json").read_text(encoding="utf-8"))
    domains = set()
    for status in ("NXDOMAIN", "SERVFAIL"):
        listed = read_domains(root / "quarantine" / (status.lower() + ".txt"))
        metadata = [r["domain"] for r in records if r["status"] == status]
        if len(metadata) != len(set(metadata)) or listed != set(metadata):
            raise ValueError(f"Карантин {status}: список и метаданные расходятся")
        if domains & listed:
            raise ValueError("Домен записан в несколько списков карантина")
        domains.update(listed)
    if len(records) != len(domains):
        raise ValueError("Неизвестный статус в метаданных карантина")
    return domains


def validate_routes(root):
    for name in ("telegram-ip.bat", "meta-ip.bat"):
        seen = set()
        for line in (root / name).read_text(encoding="utf-8").splitlines():
            match = re.fullmatch(r"route add ([\d.]+) mask ([\d.]+) 0\.0\.0\.0", line)
            if not match:
                raise ValueError(f"{name}: неверная команда маршрута")
            network = ipaddress.IPv4Network(f"{match[1]}/{match[2]}", strict=True)
            if network in seen:
                raise ValueError(f"{name}: повтор подсети {network}")
            seen.add(network)


def load_catalog(root):
    config = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
    if config["schema_version"] != 1:
        raise ValueError("Неизвестная версия catalog.json")
    quarantine = quarantine_domains(root)
    lists = {}
    owners = {}
    for path, meta in config["lists"].items():
        safe_path(path, "lists/")
        domains = read_domains(root / path)
        if not meta["sources"] or any(s not in config["sources"] for s in meta["sources"]):
            raise ValueError(f"{path}: отсутствует источник")
        if domains & quarantine:
            raise ValueError(f"{path}: домены карантина в активном списке")
        for domain in domains:
            if domain in owners:
                raise ValueError(f"{domain}: повтор в {owners[domain]} и {path}")
            owners[domain] = path
        lists[path] = domains
    actual = {p.relative_to(root).as_posix() for p in (root / "lists").rglob("*.txt")}
    if actual != set(lists):
        raise ValueError(f"Файлы lists/ и catalog.json расходятся: {actual ^ set(lists)}")
    used = set()
    for path, meta in config["bundles"].items():
        if meta["legacy"]:
            if not re.fullmatch(r"\d{2}-[a-z-]+\.txt", path):
                raise ValueError(f"Неверный путь старого сборного списка: {path}")
        else:
            safe_path(path, "categories/")
        inputs = meta["inputs"]
        if not inputs or len(inputs) != len(set(inputs)) or not set(inputs) <= set(lists):
            raise ValueError(f"{path}: пустой, повторный или неизвестный исходный список")
        used.update(inputs)
    if used != set(lists):
        raise ValueError(f"Списки без сборного файла: {set(lists) - used}")
    actual_outputs = {p.relative_to(root).as_posix() for p in (root / "categories").glob("*.txt")}
    actual_outputs.update(p.name for p in root.glob("[0-9][0-9]-*.txt"))
    extra = actual_outputs - set(config["bundles"])
    if extra:
        raise ValueError(f"Незарегистрированные сборные списки: {extra}")
    validate_routes(root)
    return config, lists


def render_outputs(root):
    config, lists = load_catalog(root)
    bundles = config["bundles"]
    outputs = {}
    for path, meta in bundles.items():
        domains = set().union(*(lists[p] for p in meta["inputs"]))
        outputs[path] = "\n".join(sorted(domains)) + "\n"

    rows = ["| Файл | Сервисы | Доменов |", "|---|---|---:|"]
    for path, meta in bundles.items():
        rows.append(f"| [{path}]({path}) | {meta['title']} | {len(outputs[path].splitlines())} |")
    readme = (root / "README.md").read_text(encoding="utf-8")
    if readme.count(BEGIN) != 1 or readme.count(END) != 1:
        raise ValueError("README.md: нужны единственные маркеры таблицы списков")
    before, rest = readme.split(BEGIN)
    _, after = rest.split(END)
    outputs["README.md"] = before + BEGIN + "\n\n" + "\n".join(rows) + "\n\n" + END + after

    index = ["# Отдельные сервисы", "", "Исходные файлы для импорта в Keenetic. Один домен на строку; поддомены включаются автоматически.", "", "Изменяйте эти файлы, затем выполните `python3 scripts/build_lists.py` из корня проекта.", "", "Источники подтверждают использование доменов, но не обязательность VPN для каждого адреса.", "Старые записи с источником `legacy` сохраняются для совместимости; их принадлежность заново не удостоверялась.", "", "| Сервис | Файл | Доменов | Источники |", "|---|---|---:|---|"]
    for path, meta in config["lists"].items():
        links = ", ".join(f"[{s}]({config['sources'][s]['url']})" for s in meta["sources"])
        index.append(f"| {meta['title']} | [{path.removeprefix('lists/')}]({path.removeprefix('lists/')}) | {len(lists[path])} | {links} |")
    outputs["lists/README.md"] = "\n".join(index) + "\n"
    return outputs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="проверить без записи файлов")
    args = parser.parse_args()
    try:
        outputs = render_outputs(ROOT)
        changed = []
        for name, content in outputs.items():
            path = ROOT / name
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                changed.append(name)
                if not args.check:
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(content, encoding="utf-8")
        if args.check and changed:
            print("Нужно пересобрать: " + ", ".join(changed), file=sys.stderr)
            return 1
        print(f"{'Проверено' if args.check else 'Собрано'} файлов: {len(outputs)}; изменено: {len(changed)}")
        return 0
    except (ValueError, KeyError, OSError) as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
