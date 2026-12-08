"""Read-only smoke tests against the real Iagon Insight API.

They run only when ``IAGON_LIVE_TESTS=1`` and ``IAGON_API_KEY`` is set, so
``pytest`` stays offline by default. Keys come from 1Password::

    just live-test

They only read: they never submit a transaction.
"""

import os
from typing import TypeVar

import httpx2
import pytest

from iagon_insight_client import AuthenticatedClient
from iagon_insight_client.api.insight_addresses import get_utxos_address_address
from iagon_insight_client.api.insight_blocks import (
    get_blocks_hash_or_number,
    get_blocks_hash_or_number_txs,
    get_blocks_latest,
)
from iagon_insight_client.api.insight_epochs import get_epochs_latest, get_epochs_latest_parameters
from iagon_insight_client.api.insight_governance import get_governance_proposals
from iagon_insight_client.api.insight_network import get_genesis, get_health, get_network
from iagon_insight_client.api.insight_pools import get_pools
from iagon_insight_client.api.insight_transactions import (
    get_tx_tx_hash,
    get_txs_tx_hash_metadata,
    get_txs_tx_hash_utxos,
)
from iagon_insight_client.models import ErrorResponse

KEY = os.environ.get("IAGON_API_KEY", "")

pytestmark = pytest.mark.skipif(
    os.environ.get("IAGON_LIVE_TESTS") != "1" or not KEY,
    reason="set IAGON_LIVE_TESTS=1 and IAGON_API_KEY (just live-test)",
)

BASE_URLS = {
    "mainnet": "https://mainnet.insight.iagon.com",
    "preprod": "https://preprod.insight.iagon.com",
    "preview": "https://preview.insight.iagon.com",
}

# Wallets that hold test ada, so their UTxO lists are not empty.
FUNDED = {
    "preprod": "addr_test1qz4jqy2zxzrv0w9st6dswdeknplytqrntffsklk87uuky08xx93gprv20sax56t0hmgj5my04kl5cajtggctfx707gyq02rsyx",
    "preview": "addr_test1qr8frtqv805mpvnpq0pqunpk4jqgapp5rp9slj899n7tkwvvf509ychrk8j0tjsazxgpmq8ytaz63nyt7qjlp3mrcn3sk7a5tm",
}

MIN_BLOCK = {"mainnet": 13_000_000, "preprod": 4_000_000, "preview": 3_000_000}


T = TypeVar("T")


def client(network: str, key: str = KEY) -> AuthenticatedClient:
    return AuthenticatedClient(
        base_url=BASE_URLS[network], token=key, raise_on_unexpected_status=True, timeout=httpx2.Timeout(60)
    )


def ok(body: T | ErrorResponse | None) -> T:
    """Fails on an error body or no body, and returns the decoded success body."""
    assert body is not None
    assert not isinstance(body, ErrorResponse), body
    return body


def recent_tx_hashes(api: AuthenticatedClient, count: int = 5) -> list[str]:
    """Returns up to ``count`` transaction hashes from the newest of the last 20 blocks."""
    latest = ok(get_blocks_latest.sync(client=api)).data
    assert latest
    assert isinstance(latest.block_no, int)
    hashes: list[str] = []
    for block_no in range(latest.block_no, latest.block_no - 20, -1):
        txs = ok(get_blocks_hash_or_number_txs.sync(str(block_no), client=api)).data
        assert txs
        assert isinstance(txs.txs, list)
        hashes += txs.txs
        if len(hashes) >= count:
            return hashes[:count]
    assert hashes, "no transactions in the last 20 blocks"
    return hashes


@pytest.mark.parametrize("network", list(BASE_URLS))
class TestEveryNetwork:
    def test_health(self, network: str) -> None:
        with client(network) as api:
            body = ok(get_health.sync(client=api))
        assert body.success is True

    def test_latest_block(self, network: str) -> None:
        with client(network) as api:
            block = ok(get_blocks_latest.sync(client=api)).data
            assert block
            assert isinstance(block.hash_, str)
            assert len(block.hash_) == 64
            assert isinstance(block.block_no, int)
            assert block.block_no > MIN_BLOCK[network]
            ok(get_blocks_hash_or_number.sync(block.hash_, client=api))

    def test_epoch_parameters_and_genesis(self, network: str) -> None:
        with client(network) as api:
            for call in (get_network, get_epochs_latest, get_epochs_latest_parameters, get_genesis):
                ok(call.sync(client=api))

    def test_address_utxos(self, network: str) -> None:
        with client(network) as api:
            address = FUNDED.get(network)
            if address is None:  # mainnet: take an output address from a recent transaction
                utxos = ok(get_txs_tx_hash_utxos.sync(recent_tx_hashes(api, 1)[0], client=api)).data
                assert utxos
                assert isinstance(utxos.outputs, list)
                address = utxos.outputs[0].address
                assert isinstance(address, str)
            body = ok(get_utxos_address_address.sync(address, client=api, limit=10))
            assert body.data, f"no UTxOs at {address}"

    def test_bad_key(self, network: str) -> None:
        with client(network, "not-a-real-key") as api:
            response = get_blocks_latest.sync_detailed(client=api)
        assert response.status_code == 401
        assert isinstance(response.parsed, ErrorResponse)
        assert response.parsed.success is False


class TestMainnetSweep:
    """Decodes real responses for routes whose published schemas came from one example."""

    def test_transactions(self) -> None:
        with client("mainnet") as api:
            for tx_hash in recent_tx_hashes(api):
                for call in (get_tx_tx_hash, get_txs_tx_hash_utxos, get_txs_tx_hash_metadata):
                    ok(call.sync(tx_hash, client=api))

    def test_pools_and_proposals(self) -> None:
        with client("mainnet") as api:
            assert ok(get_pools.sync(client=api, limit=10)).data
            ok(get_governance_proposals.sync(client=api, limit=10))
