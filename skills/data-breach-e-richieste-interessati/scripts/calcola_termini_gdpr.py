#!/usr/bin/env python3
"""Calcolo deterministico dei termini GDPR: 72 ore Data Breach (art. 33) e 30/90 giorni DSAR (art. 12).

Usa solo la libreria standard Python.
Exit code: 0 = nessun caso scaduto o critico, 2 = scaduti o critici/urgenti rilevati, 1 = errore.
"""

from __future__ import annotations

import argparse
import csv
import datetime as dt
import json
import sys
from pathlib import Path

CLOSED_STATES = {"chiusa", "chiuso", "notificata", "archiviata", "evasa", "risolta"}


def now_local() -> dt.datetime:
    return dt.datetime.now().astimezone()


def parse_datetime(raw: str | None) -> dt.datetime:
    if raw is None or not raw.strip():
        raise ValueError("Data/ora mancante")
    text = raw.strip()
    try:
        parsed = dt.datetime.fromisoformat(text.replace("Z", "+00:00"))
        if parsed.tzinfo is None:
            return parsed.replace(tzinfo=now_local().tzinfo)
        return parsed
    except ValueError:
        pass
    for fmt in (
        "%d/%m/%Y %H:%M",
        "%d/%m/%Y %H:%M:%S",
        "%Y-%m-%d %H:%M",
        "%Y-%m-%d %H:%M:%S",
        "%d-%m-%Y %H:%M",
    ):
        try:
            return dt.datetime.strptime(text, fmt).replace(tzinfo=now_local().tzinfo)
        except ValueError:
            continue
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y"):
        try:
            d = dt.datetime.strptime(text, fmt).date()
            return dt.datetime(d.year, d.month, d.day, 9, 0, tzinfo=now_local().tzinfo)
        except ValueError:
            continue
    raise ValueError(f"Formato data/ora non riconosciuto: {raw!r}")


def parse_date(raw: str | None) -> dt.date:
    if raw is None or not raw.strip():
        raise ValueError("Data mancante")
    text = raw.strip().split(" ")[0].split("T")[0]
    for fmt in ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%d.%m.%Y"):
        try:
            return dt.datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    raise ValueError(f"Formato data non riconosciuto: {raw!r}")


def read_csv(path: Path) -> list[dict[str, str]]:
    content = path.read_text(encoding="utf-8-sig")
    sample = "\n".join(content.splitlines()[:15])
    try:
        delimiter = csv.Sniffer().sniff(sample, delimiters=";,\t").delimiter
    except csv.Error:
        delimiter = ";" if sample.count(";") >= sample.count(",") else ","
    reader = csv.DictReader(content.splitlines(), delimiter=delimiter)
    if not reader.fieldnames:
        raise ValueError(f"Intestazioni mancanti in {path}")
    return [
        {(k.strip() if k else ""): (v.strip() if v else "") for k, v in row.items()}
        for row in reader
        if any((v or "").strip() for v in row.values())
    ]


def evaluate_breach(start: dt.datetime, ref: dt.datetime) -> dict:
    deadline = start + dt.timedelta(hours=72)
    remaining_sec = (deadline - ref).total_seconds()
    remaining_hours = round(remaining_sec / 3600.0, 2)
    if remaining_hours < 0:
        livello = "SCADUTO"
    elif remaining_hours <= 12:
        livello = "CRITICO"
    elif remaining_hours <= 36:
        livello = "URGENTE"
    else:
        livello = "ATTIVO"
    return {
        "livello": livello,
        "conoscenza": start.isoformat(),
        "scadenza_72h": deadline.isoformat(),
        "ore_residue": remaining_hours,
    }


def evaluate_dsar(received: dt.date, ref_date: dt.date, extended: bool) -> dict:
    base_deadline = received + dt.timedelta(days=30)
    effective_deadline = received + dt.timedelta(days=90) if extended else base_deadline
    days_left = (effective_deadline - ref_date).days
    if days_left < 0:
        livello = "SCADUTO"
    elif days_left <= 5:
        livello = "CRITICO"
    elif days_left <= 10:
        livello = "URGENTE"
    else:
        livello = "ATTIVO"
    return {
        "livello": livello,
        "data_ricezione": received.isoformat(),
        "scadenza_30gg": base_deadline.isoformat(),
        "proroga_attivata": extended,
        "scadenza_effettiva": effective_deadline.isoformat(),
        "giorni_residui": days_left,
    }


def cmd_breach(args: argparse.Namespace) -> tuple[dict, int]:
    rows = read_csv(Path(args.file))
    ref = parse_datetime(args.ora_riferimento) if args.ora_riferimento else now_local()
    items = []
    errors = []
    for idx, row in enumerate(rows, start=2):
        stato = row.get("stato", "").strip().lower()
        if stato in CLOSED_STATES and not args.includi_chiusi:
            continue
        case_id = row.get("id", f"riga-{idx}")
        try:
            start = parse_datetime(row.get("data_ora_conoscenza"))
        except ValueError as exc:
            errors.append({"riga": idx, "id": case_id, "errore": str(exc)})
            continue
        ev = evaluate_breach(start, ref)
        items.append(
            {
                "id": case_id,
                "titolo": row.get("titolo", ""),
                "stato": row.get("stato", "aperto"),
                "rischio_preliminare": row.get("rischio_preliminare", ""),
                "notifica_garante": row.get("notifica_garante", ""),
                **ev,
                "note": row.get("note", ""),
            }
        )
    items.sort(key=lambda item: item["ore_residue"])
    critical = any(i["livello"] in {"SCADUTO", "CRITICO", "URGENTE"} for i in items) or bool(errors)
    payload = {
        "controllo": "data_breach_72h",
        "riferimento": ref.isoformat(),
        "casi_aperti": len(items),
        "casi": items,
        "errori_lettura": errors,
    }
    return payload, (2 if critical else 0)


def cmd_dsar(args: argparse.Namespace) -> tuple[dict, int]:
    rows = read_csv(Path(args.file))
    ref_date = parse_date(args.data_riferimento) if args.data_riferimento else dt.date.today()
    items = []
    errors = []
    for idx, row in enumerate(rows, start=2):
        stato = row.get("stato", "").strip().lower()
        if stato in CLOSED_STATES and not args.includi_chiusi:
            continue
        case_id = row.get("id", f"riga-{idx}")
        try:
            received = parse_date(row.get("data_ricezione"))
        except ValueError as exc:
            errors.append({"riga": idx, "id": case_id, "errore": str(exc)})
            continue
        ext_raw = row.get("proroga_attivata", "").strip().lower()
        extended = ext_raw in {"si", "sì", "true", "1", "yes"}
        ev = evaluate_dsar(received, ref_date, extended)
        items.append(
            {
                "id": case_id,
                "richiedente_codice": row.get("richiedente_codice", ""),
                "tipo_diritto": row.get("tipo_diritto", ""),
                "stato": row.get("stato", "aperta"),
                **ev,
                "note": row.get("note", ""),
            }
        )
    items.sort(key=lambda item: item["giorni_residui"])
    critical = any(i["livello"] in {"SCADUTO", "CRITICO"} for i in items) or bool(errors)
    payload = {
        "controllo": "richieste_interessati_dsar",
        "data_riferimento": ref_date.isoformat(),
        "richieste_aperte": len(items),
        "richieste": items,
        "errori_lettura": errors,
    }
    return payload, (2 if critical else 0)


def cmd_singolo(args: argparse.Namespace) -> tuple[dict, int]:
    if args.tipo == "breach":
        ref = parse_datetime(args.riferimento) if args.riferimento else now_local()
        start = parse_datetime(args.inizio)
        ev = evaluate_breach(start, ref)
        payload = {"controllo": "singolo_data_breach_72h", "riferimento": ref.isoformat(), **ev}
        return payload, (2 if ev["livello"] in {"SCADUTO", "CRITICO"} else 0)
    ref_date = parse_date(args.riferimento) if args.riferimento else dt.date.today()
    received = parse_date(args.inizio)
    ev = evaluate_dsar(received, ref_date, args.proroga)
    payload = {"controllo": "singolo_dsar", "data_riferimento": ref_date.isoformat(), **ev}
    return payload, (2 if ev["livello"] in {"SCADUTO", "CRITICO"} else 0)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Calcola esattamente i termini GDPR (72 ore data breach e 30/90 giorni DSAR)."
    )
    sub = parser.add_subparsers(dest="comando", required=True)

    p_b = sub.add_parser("breach", help="Controlla scadenze 72h su registro-violazioni.csv")
    p_b.add_argument("--file", required=True, help="CSV registro violazioni")
    p_b.add_argument("--ora-riferimento", help="Timestamp ISO di riferimento")
    p_b.add_argument("--includi-chiusi", action="store_true", help="Includi casi già chiusi")
    p_b.set_defaults(func=cmd_breach)

    p_d = sub.add_parser("dsar", help="Controlla scadenze 30/90gg su registro-dsar.csv")
    p_d.add_argument("--file", required=True, help="CSV registro richieste interessati")
    p_d.add_argument("--data-riferimento", help="Data riferimento YYYY-MM-DD")
    p_d.add_argument("--includi-chiusi", action="store_true", help="Includi richieste chiuse")
    p_d.set_defaults(func=cmd_dsar)

    p_s = sub.add_parser("singolo", help="Calcolo rapido su un singolo evento")
    p_s.add_argument("--tipo", choices=("breach", "dsar"), required=True)
    p_s.add_argument("--inizio", required=True, help="Data/ora conoscenza breach o data ricezione DSAR")
    p_s.add_argument("--riferimento", help="Data/ora di riferimento (opzionale)")
    p_s.add_argument("--proroga", action="store_true", help="Solo DSAR: attiva proroga +60gg")
    p_s.set_defaults(func=cmd_singolo)

    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()
    try:
        payload, code = args.func(args)
    except (OSError, ValueError) as exc:
        print(json.dumps({"errore": str(exc)}, ensure_ascii=False, indent=2), file=sys.stderr)
        return 1
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
