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

    cif = a.fob + a.freight + a.insurance
    duty = cif * (a.duty_pct / 100.0)
    vat = (cif + duty) * (a.vat_pct / 100.0)
    total_landed = cif + duty + vat + a.broker
    per_unit = total_landed / max(1, a.units)

    print(f"FOB Value:          ${a.fob:,.2f}")
    print(f"CIF Value:          ${cif:,.2f}")
    print(f"Customs Duty ({a.duty_pct:.1f}%): ${duty:,.2f}")
    print(f"Import VAT ({a.vat_pct:.1f}%):   ${vat:,.2f}")
    print(f"Broker & Drayage:   ${a.broker:,.2f}")
    print("-" * 36)
    print(f"Total Landed Cost:  ${total_landed:,.2f}")
    print(f"Landed Cost / Unit: ${per_unit:,.2f} ({a.units:,} units)")
    if a.cbm > 0 or a.weight_kg > 0:
        vol_kg = a.cbm * 167.0
        chargeable = max(a.weight_kg, vol_kg)
        print(f"Air Chargeable Wt:  {chargeable:,.1f} kg (actual {a.weight_kg:,.1f} kg vs volumetric {vol_kg:,.1f} kg)")
    if a.sell_price > 0:
        margin = ((a.sell_price - per_unit) / a.sell_price) * 100.0
        print(f"Gross Margin @ ${a.sell_price:,.2f}: {margin:.1f}% (${a.sell_price - per_unit:,.2f}/unit)")


if __name__ == "__main__":
    main()
