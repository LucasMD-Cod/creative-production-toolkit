#!/usr/bin/env python3
"""Private, local-first lead tracker and quote calculator for creative services."""
from __future__ import annotations

import argparse
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_DB = Path(".local/client-pipeline.json")
STATUSES = ("new", "contacted", "qualified", "proposal", "won", "lost")


def load_db(path: Path) -> dict:
    if not path.exists():
        return {"version": 1, "leads": []}
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("version") != 1 or not isinstance(data.get("leads"), list):
        raise ValueError(f"Unsupported or invalid client database: {path}")
    return data


def save_db(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    temp.replace(path)


def add_lead(path: Path, business: str, service: str, channel: str,
             contact: str = "", notes: str = "") -> dict:
    if not business.strip() or not service.strip() or not channel.strip():
        raise ValueError("business, service and channel are required")
    data = load_db(path)
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    lead = {
        "id": uuid.uuid4().hex[:8],
        "business": business.strip(),
        "service": service.strip(),
        "channel": channel.strip(),
        "contact": contact.strip(),
        "notes": notes.strip(),
        "status": "new",
        "created_at": now,
        "updated_at": now,
    }
    data["leads"].append(lead)
    save_db(path, data)
    return lead


def update_lead(path: Path, lead_id: str, status: str | None = None,
                notes: str | None = None) -> dict:
    if status is not None and status not in STATUSES:
        raise ValueError(f"status must be one of: {', '.join(STATUSES)}")
    data = load_db(path)
    for lead in data["leads"]:
        if lead["id"] == lead_id:
            if status is not None:
                lead["status"] = status
            if notes is not None:
                lead["notes"] = notes.strip()
            lead["updated_at"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
            save_db(path, data)
            return lead
    raise ValueError(f"Lead not found: {lead_id}")


def calculate_quote(hours: float, hourly_rate: float, direct_costs: float = 0,
                    fee_percent: float = 0, contingency_percent: float = 10) -> dict:
    if hours < 0 or hourly_rate < 0 or direct_costs < 0:
        raise ValueError("hours, hourly_rate and direct_costs must be >= 0")
    if not 0 <= fee_percent < 100 or contingency_percent < 0:
        raise ValueError("fee_percent must be 0-99.99 and contingency_percent >= 0")
    labor = hours * hourly_rate
    subtotal = labor + direct_costs
    contingency = subtotal * contingency_percent / 100
    before_fees = subtotal + contingency
    total = before_fees / (1 - fee_percent / 100)
    return {
        "labor": round(labor, 2),
        "direct_costs": round(direct_costs, 2),
        "contingency": round(contingency, 2),
        "fee_percent": fee_percent,
        "recommended_price": round(total, 2),
        "hours": hours,
        "hourly_rate": hourly_rate,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB,
                        help=f"Private local JSON database (default: {DEFAULT_DB})")
    commands = parser.add_subparsers(dest="command", required=True)
    lead = commands.add_parser("lead", help="Manage prospective clients")
    actions = lead.add_subparsers(dest="action", required=True)
    add = actions.add_parser("add")
    add.add_argument("--business", required=True)
    add.add_argument("--service", required=True)
    add.add_argument("--channel", required=True)
    add.add_argument("--contact", default="")
    add.add_argument("--notes", default="")
    listing = actions.add_parser("list")
    listing.add_argument("--status", choices=STATUSES)
    update = actions.add_parser("update")
    update.add_argument("id")
    update.add_argument("--status", choices=STATUSES)
    update.add_argument("--notes")
    quote = commands.add_parser("quote", help="Calculate a service price floor")
    quote.add_argument("--hours", type=float, required=True)
    quote.add_argument("--hourly-rate", type=float, required=True)
    quote.add_argument("--costs", type=float, default=0)
    quote.add_argument("--fees-percent", type=float, default=0)
    quote.add_argument("--contingency-percent", type=float, default=10)
    args = parser.parse_args()

    if args.command == "quote":
        result = calculate_quote(args.hours, args.hourly_rate, args.costs,
                                 args.fees_percent, args.contingency_percent)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    elif args.action == "add":
        lead = add_lead(args.db, args.business, args.service, args.channel,
                        args.contact, args.notes)
        print(f"Lead {lead['id']} created: {lead['business']} [{lead['status']}]")
    elif args.action == "list":
        leads = load_db(args.db)["leads"]
        if args.status:
            leads = [item for item in leads if item["status"] == args.status]
        for item in leads:
            print(f"{item['id']} | {item['status']} | {item['business']} | "
                  f"{item['service']} | {item['channel']}")
        print(f"Total: {len(leads)} lead(s)")


if __name__ == "__main__":
    main()
