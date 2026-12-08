# iagon-insight-python-client

A typed Python client for the [Iagon Insight](https://insight.iagon.com) native Cardano API (`/v1`), generated with [openapi-python-client](https://github.com/openapi-generators/openapi-python-client).

Iagon Insight serves **mainnet** (`https://mainnet.insight.iagon.com`), **preprod** (`https://preprod.insight.iagon.com`) and **preview** (`https://preview.insight.iagon.com`). One `iagi_` key works on all three.

## Install

```bash
pip install iagon-insight-python-client
```

## Use

```python
from iagon_insight_client import AuthenticatedClient
from iagon_insight_client.api.insight_epochs import get_epochs_latest

client = AuthenticatedClient(base_url="https://mainnet.insight.iagon.com", token="iagi_...")
epoch = get_epochs_latest.sync(client=client)
```

Every route has `sync`, `sync_detailed`, `asyncio` and `asyncio_detailed` calls. A documented error comes back as an `ErrorResponse`; pass `raise_on_unexpected_status=True` to raise on anything undocumented. The client runs on [httpx2](https://github.com/pydantic/httpx2).

For a ready-made PyCardano chain context, use `IagonInsightChainContext` from [pccontext](https://github.com/KINGH242/pccontext).

## The spec

`openapi.json` is built from Iagon's published document (`scripts/upstream-openapi.json`) by `scripts/fix-openapi.py`. It keeps only the native `/v1` API and corrects types the published document gets wrong. It is the same document [swift-iagon-insight-api](https://github.com/Kingpin-Apps/swift-iagon-insight-api) uses.

```bash
curl -sS -o scripts/upstream-openapi.json https://insight.iagon.com/docs/api/openapi.json
just fix-spec
just regenerate
just check
```

Review the diff after regenerating: newer generators can rename fields.

## Live tests

```bash
just live-test
```

`op run` gets `IAGON_API_KEY` from 1Password for that command only. The live tests read the tip, protocol parameters, genesis and an address's UTxOs on mainnet, preprod and preview, check that a bad key gets a 401 `ErrorResponse`, and decode recent mainnet transactions, pools and governance proposals. They only read: they never submit a transaction. Without `IAGON_LIVE_TESTS=1` and a key they are skipped, so `just test` makes no network requests.

## Development

```bash
just sync     # install
just check    # lint, type-check, test
just bump     # version, changelog and tag; a pushed v* tag publishes to PyPI
```

## Licence

MIT
