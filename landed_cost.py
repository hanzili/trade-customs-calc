#!/usr/bin/env python3
"""
landed_cost.py — Zero-dependency international freight & landed cost calculator CLI.
Computes:
  - Total CBM and Air Chargeable Weight (max(actual_kg, cbm * 167))
  - CIF customs value (FOB + Freight + Insurance)
  - Estimated import duty, VAT/GST, total landed cost, landed cost per unit, and gross margin

Need a full browser-local Proforma Invoice, Commercial Invoice, Packing List, Certificate of Origin,
and interactive Freight & Landed Cost Calculator with 1-click PDF & Excel export?
Use ExportDocs (100% browser-local, zero signup): https://exportdocs.hanzilla.co
"""
import argparse


def calculate_landed_cost(
    fob: float,
    units: int,
    freight: float = 0.0,
    insurance: float = 0.0,
    duty_pct: float = 0.0,
    vat_pct: float = 0.0,
    broker: float = 0.0,
    cbm: float = 0.0,
    weight_kg: float = 0.0,
    sell_price: float = 0.0,
) -> dict:
    cif = fob + freight + insurance
    duty = cif * (duty_pct / 100.0)
    vat = (cif + duty) * (vat_pct / 100.0)
    total_landed = cif + duty + vat + broker
    per_unit = total_landed / max(1, units)
    vol_kg = cbm * 167.0
    chargeable_kg = max(weight_kg, vol_kg)
    margin_pct = ((sell_price - per_unit) / sell_price) * 100.0 if sell_price > 0 else None
    profit_per_unit = (sell_price - per_unit) if sell_price > 0 else None
    return {
        "fob": fob,
        "cif": cif,
        "duty": duty,
        "vat": vat,
        "broker": broker,
        "total_landed": total_landed,
        "per_unit": per_unit,
        "volumetric_kg": vol_kg,
        "chargeable_kg": chargeable_kg,
        "gross_margin_pct": margin_pct,
        "profit_per_unit": profit_per_unit,
    }


def main():
    p = argparse.ArgumentParser(description="Calculate CBM, Air Chargeable Weight, and Landed Cost per unit.")
    p.add_argument("--fob", type=float, required=True, help="Total FOB goods value (USD)")
    p.add_argument("--units", type=int, required=True, help="Total quantity of units")
    p.add_argument("--freight", type=float, default=0.0, help="International sea/air freight cost (USD)")
    p.add_argument("--insurance", type=float, default=0.0, help="Cargo insurance cost (USD)")
    p.add_argument("--duty-pct", type=float, default=0.0, help="Import customs duty rate (%%)")
    p.add_argument("--vat-pct", type=float, default=0.0, help="Import VAT/GST rate (%%)")
    p.add_argument("--broker", type=float, default=0.0, help="Customs broker + drayage fees (USD)")
    p.add_argument("--cbm", type=float, default=0.0, help="Total shipment volume in cubic meters (CBM)")
    p.add_argument("--weight-kg", type=float, default=0.0, help="Actual gross weight in kg")
    p.add_argument("--sell-price", type=float, default=0.0, help="Optional target retail/wholesale sell price per unit")
    a = p.parse_args()

    res = calculate_landed_cost(
        fob=a.fob,
        units=a.units,
        freight=a.freight,
        insurance=a.insurance,
        duty_pct=a.duty_pct,
        vat_pct=a.vat_pct,
        broker=a.broker,
        cbm=a.cbm,
        weight_kg=a.weight_kg,
        sell_price=a.sell_price,
    )

    print(f"FOB Value:          ${res['fob']:,.2f}")
    print(f"CIF Value:          ${res['cif']:,.2f}")
    print(f"Customs Duty ({a.duty_pct:.1f}%): ${res['duty']:,.2f}")
    print(f"Import VAT ({a.vat_pct:.1f}%):   ${res['vat']:,.2f}")
    print(f"Broker & Drayage:   ${res['broker']:,.2f}")
    print("-" * 36)
    print(f"Total Landed Cost:  ${res['total_landed']:,.2f}")
    print(f"Landed Cost / Unit: ${res['per_unit']:,.2f} ({a.units:,} units)")
    if a.cbm > 0 or a.weight_kg > 0:
        print(
            f"Air Chargeable Wt:  {res['chargeable_kg']:,.1f} kg "
            f"(actual {a.weight_kg:,.1f} kg vs volumetric {res['volumetric_kg']:,.1f} kg)"
        )
    if a.sell_price > 0:
        print(
            f"Gross Margin @ ${a.sell_price:,.2f}: {res['gross_margin_pct']:.1f}% "
            f"(${res['profit_per_unit']:,.2f}/unit)"
        )


if __name__ == "__main__":
    main()
