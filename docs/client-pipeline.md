# Private client pipeline

The toolkit includes a local-first lead tracker for the first service revenue
cycle. It stores contact and deal details on the operator's machine, not in
GitHub issues or committed files.

## Add and manage leads

```bash
python tools/client_pipeline.py lead add --business "Studio Exemplo" --service "Vídeo vertical" --channel "Instagram" --notes "Solicitou orçamento"
python tools/client_pipeline.py lead list
python tools/client_pipeline.py lead list --status proposal
python tools/client_pipeline.py lead update 1234abcd --status qualified --notes "Briefing agendado"
```

Statuses: `new`, `contacted`, `qualified`, `proposal`, `won`, `lost`.

The default database is `.local/client-pipeline.json`. That directory is
ignored by Git. Back it up privately; never commit client contact details,
private briefs, credentials, or personal data.

## Calculate a price floor

```bash
python tools/client_pipeline.py quote --hours 4 --hourly-rate 60 --costs 25 --fees-percent 5 --contingency-percent 10
```

The calculator includes labor, direct costs, contingency, and percentage fees.
It does not guess taxes, market prices, or the operator's target hourly rate.
Set the hourly rate and fee assumptions deliberately for each service.

## Operating cadence

1. Register each qualified prospect and the service requested.
2. Update the status after every real interaction.
3. Calculate the price floor before sending a proposal.
4. Record whether the work was won or lost and why.
5. For completed jobs, compare estimated hours with actual time and refine the
   next quote.

This is a private single-operator tracker, not a hosted CRM or multi-user system.
