import argparse
import json
from pathlib import Path

from ux_checks import CHECKS, scan


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "evals/rules.json"
CASES = ROOT / "evals/cases.json"
SPLITS = ("desarrollo", "validacion")


def load():
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    cases = json.loads(CASES.read_text(encoding="utf-8"))
    rules = config["active"] + config["candidates"]
    if len(set(rules)) != len(rules) or set(rules) != set(CHECKS):
        raise ValueError("El catálogo debe registrar cada detector una sola vez.")
    if len({case["id"] for case in cases}) != len(cases):
        raise ValueError("Hay identificadores repetidos en los casos.")
    for case in cases:
        if case["rule"] not in CHECKS or case["split"] not in SPLITS or type(case["issue"]) is not bool:
            raise ValueError(f"Caso incorrecto: {case['id']}")
    for rule in rules:
        for split in SPLITS:
            coverage = {case["issue"] for case in cases if case["rule"] == rule and case["split"] == split}
            if coverage != {False, True}:
                raise ValueError(f"Falta un caso con problema o un control para {rule}, {split}.")
    return config, cases


def evaluate(cases, active):
    return {
        case["id"]: bool(list(scan(case["html"], [case["rule"]]))) == case["issue"]
        if case["rule"] in active else not case["issue"]
        for case in cases
    }


def summarize(cases, results):
    for split in SPLITS:
        ids = [case["id"] for case in cases if case["split"] == split]
        print(f"{split}: {sum(results[case_id] for case_id in ids)}/{len(ids)} casos")


def verify(cases, active, results):
    failures = [case["id"] for case in cases if case["rule"] in active and not results[case["id"]]]
    if failures:
        raise ValueError("Fallaron casos de reglas activas: " + ", ".join(failures))


def propose(config, cases, baseline, apply):
    for rule in config["candidates"]:
        active = config["active"] + [rule]
        candidate = evaluate(cases, active)
        if any(baseline[case_id] and not passed for case_id, passed in candidate.items()):
            continue
        if not all(candidate[case["id"]] for case in cases if case["rule"] == rule):
            continue
        improved_splits = {
            case["split"] for case in cases if candidate[case["id"]] and not baseline[case["id"]]
        }
        if improved_splits != set(SPLITS):
            continue
        print(f"Candidata aprobada por la evaluación: {rule}")
        summarize(cases, candidate)
        if apply:
            config["active"] = active
            config["candidates"].remove(rule)
            tmp = CONFIG.with_suffix(".tmp")
            tmp.write_text(json.dumps(config, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
            tmp.replace(CONFIG)
        return
    print("No hay una candidata que mejore ambos grupos de casos.")


def main():
    parser = argparse.ArgumentParser(description="Evalúa reglas UX/UI y propone activar una por ciclo.")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("test", help="Comprueba los casos de las reglas activas.")
    proposal = commands.add_parser("propose", help="Compara la base con cada regla candidata.")
    proposal.add_argument("--apply", action="store_true", help="Actualiza el catálogo local.")
    analyzer = commands.add_parser("audit", help="Examina un fragmento de HTML renderizado.")
    analyzer.add_argument("html", type=Path)
    args = parser.parse_args()
    config, cases = load()
    active = config["active"]
    if args.command == "audit":
        for rule, line, message in scan(args.html.read_text(encoding="utf-8-sig"), active):
            print(f"{args.html}:{line} [{rule}] {message}")
        return
    baseline = evaluate(cases, active)
    print("Base actual")
    summarize(cases, baseline)
    verify(cases, active, baseline)
    if args.command == "propose":
        propose(config, cases, baseline, args.apply)


if __name__ == "__main__":
    main()
