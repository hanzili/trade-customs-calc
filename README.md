# trade-customs-calc

A zero-dependency Python CLI for international importers, exporters, and Amazon/Shopify sellers to calculate **CIF customs value, import duty, VAT/GST, landed cost per unit, gross margin, and Air Chargeable Weight (`167 kg/CBM`)**.

> **Need to generate linked Proforma Invoices, Commercial Invoices, Packing Lists, and Certificates of Origin in PDF & Excel—plus an interactive Freight & Landed Cost Calculator right in your browser?**
> Use **[ExportDocs](https://exportdocs.hanzilla.co)** — 100% browser-local trade document suite:
> - [Proforma Invoice Generator](https://exportdocs.hanzilla.co/proforma-invoice-generator)
> - [Commercial Invoice Generator](https://exportdocs.hanzilla.co/commercial-invoice-generator)
> - [Packing List Generator](https://exportdocs.hanzilla.co/packing-list-generator)
> - [Certificate of Origin Template](https://exportdocs.hanzilla.co/certificate-of-origin-template)
> - [Freight Quote & Landed Cost Calculator](https://exportdocs.hanzilla.co/freight-quote-calculator)

## Quick Usage

```bash
python3 landed_cost.py \
  --fob 18500 --units 1000 --freight 1450 --insurance 120 \
  --duty-pct 6.5 --vat-pct 0 --broker 380 --cbm 6.4 --weight-kg 890 \
  --sell-price 49.00
```

## Running Tests

```bash
python3 -m unittest discover -s tests -v
```

## License

MIT
