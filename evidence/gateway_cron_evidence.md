# Gateway + automatic cron evidence

- Date: 2026-12-01
- Gateway command: `hermes gateway run --replace -v`
- Gateway PID: 12648
- Log lines:

```text
2026-12-01 13:18:09,993 WARNING gateway.run: No messaging platforms enabled.
2026-12-01 13:18:09,993 INFO gateway.run: Gateway will continue running for cron job execution.
2026-12-01 13:18:10,144 INFO gateway.run: Press Ctrl+C to stop
```

- `hermes cron status`:

```text
✓ Gateway is running — cron jobs will fire automatically
  PID: 12648
  Ticker heartbeat: 6s ago
```

- Automatic one-shot job:
  - Job ID: `258bdd5be23b`
  - Name: `c10h-gateway-smoke`
  - Scheduled: `2026-12-01T13:20:43+08:00`
  - Actual run: `2026-12-01 13:21:11` (gateway ticker, no manual `cron run`)
  - Output: `evidence/cron_gateway_auto_2026-12-01_13-21-11.md`

## Limitation

Gateway runs with **0 messaging platforms** because `TELEGRAM_BOT_TOKEN` is absent. It is a valid cron executor, not a Telegram-connected gateway.
