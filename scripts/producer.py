
import argparse
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

CITIES = ["Rabat", "Casablanca", "Sale", "Marrakech", "Tanger",
          "Fes", "Agadir", "Meknes", "Kenitra", "Oujda"]

CHANNELS = ["APP", "QR", "USSD"]
STATUSES = ["COMPLETED", "COMPLETED", "COMPLETED",
            "REJECTED", "INITIATED", "AUTHORIZED", "REVERSED"]

MERCHANT_CATEGORIES = [
    "epicerie", "carburant", "telecom", "restauration",
    "pharmacie", "e-commerce"
]


def generate_transaction(i):
    tx_type = random.choices(["P2M", "P2P"], weights=[75, 25])[0]
    city = random.choice(CITIES)

    if tx_type == "P2M":
        payee_id = f"M-{random.randint(1, 300):03d}"
    else:
        payee_id = f"W-{random.randint(1, 20000):05d}"

    event_time = datetime.now(timezone.utc) - timedelta(
        seconds=random.randint(0, 30 * 24 * 3600)
    )

    return {
        "tx_id": f"TX-{i:08d}",
        "type": tx_type,
        "payer_wallet": f"W-{random.randint(1, 20000):05d}",
        "payee_id": payee_id,
        "device_id": f"D-{random.randint(1, 5000):05d}",
        "city": city,
        "channel": random.choice(CHANNELS),
        "status": random.choice(STATUSES),
        "amount_mad": round(random.uniform(5, 5000), 2),
        "event_time": event_time.isoformat().replace("+00:00", "Z")
    }


def generate_file(n, output):
    output.parent.mkdir(parents=True, exist_ok=True)

    with output.open("w", encoding="utf-8") as f:
        for i in range(1, n + 1):
            transaction = generate_transaction(i)
            f.write(json.dumps(transaction, ensure_ascii=False) + "\n")

    print(f"Fichier généré : {output}")
    print(f"Nombre de transactions : {n}")


def main():
    parser = argparse.ArgumentParser(
        description="Générateur de transactions SahlPay"
    )
    parser.add_argument("--mode", choices=["file"], required=True)
    parser.add_argument("--n", type=int, default=50000)
    args = parser.parse_args()

    if args.n <= 0:
        parser.error("--n doit être supérieur à zéro")

    output = Path(__file__).resolve().parent.parent / "data" / "raw" / "transactions_history.jsonl"
    generate_file(args.n, output)


if __name__ == "__main__":
    main()
