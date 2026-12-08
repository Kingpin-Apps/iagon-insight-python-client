"""The generated client against a stand-in server (httpx2.MockTransport)."""

import importlib
import importlib.metadata
import pkgutil

import httpx2
import pytest

import iagon_insight_client
from iagon_insight_client import AuthenticatedClient, Client
from iagon_insight_client.api.insight_epochs import get_epochs_latest, get_epochs_latest_parameters
from iagon_insight_client.errors import UnexpectedStatus
from iagon_insight_client.models.error_response import ErrorResponse
from iagon_insight_client.models.get_epochs_latest_response_200 import GetEpochsLatestResponse200

BASE_URL = "https://preprod.insight.iagon.com"

MODULES = sorted(m.name for m in pkgutil.walk_packages(iagon_insight_client.__path__, "iagon_insight_client."))
ENDPOINTS = [name for name in MODULES if name.count(".") == 3 and name.startswith("iagon_insight_client.api.")]


class FakeInsight:
    """Answers each request from ``responses``, by path, and records it."""

    def __init__(self) -> None:
        self.requests: list[httpx2.Request] = []
        self.responses: dict[str, httpx2.Response] = {
            "/v1/epochs/latest": httpx2.Response(200, json={"success": True, "data": {"epoch": 290}}),
        }

    def __call__(self, request: httpx2.Request) -> httpx2.Response:
        self.requests.append(request)
        return self.responses.get(request.url.path, httpx2.Response(200, json={"success": True, "data": {}}))

    @property
    def transport(self) -> httpx2.MockTransport:
        return httpx2.MockTransport(self)


@pytest.fixture
def server() -> FakeInsight:
    return FakeInsight()


def test_version_matches_the_package_metadata() -> None:
    assert importlib.metadata.version("iagon-insight-python-client") == iagon_insight_client.__version__


@pytest.mark.parametrize("name", MODULES)
def test_every_module_imports(name: str) -> None:
    importlib.import_module(name)


@pytest.mark.parametrize("name", ENDPOINTS)
def test_every_endpoint_has_sync_and_async_calls(name: str) -> None:
    """Routes with no typed response body have only the ``_detailed`` calls."""
    module = importlib.import_module(name)
    for function in ("sync_detailed", "asyncio_detailed"):
        assert callable(getattr(module, function)), f"{name}.{function}"
    assert hasattr(module, "sync") == hasattr(module, "asyncio"), name


def test_sync_call(server: FakeInsight) -> None:
    client = Client(base_url=BASE_URL, httpx_args={"transport": server.transport})

    epoch = get_epochs_latest.sync(client=client)

    assert isinstance(epoch, GetEpochsLatestResponse200)
    assert epoch.success is True
    assert server.requests[0].method == "GET"
    assert str(server.requests[0].url) == f"{BASE_URL}/v1/epochs/latest"


async def test_async_call(server: FakeInsight) -> None:
    client = Client(base_url=BASE_URL, httpx_args={"transport": server.transport})

    epoch = await get_epochs_latest.asyncio(client=client)

    assert isinstance(epoch, GetEpochsLatestResponse200)


def test_query_parameters(server: FakeInsight) -> None:
    client = Client(base_url=BASE_URL, httpx_args={"transport": server.transport})

    get_epochs_latest_parameters.sync_detailed(client=client, cost_models=True)

    assert server.requests[0].url.params == httpx2.QueryParams({"costModels": "true"})


def test_authenticated_client_sends_a_bearer_key(server: FakeInsight) -> None:
    client = AuthenticatedClient(base_url=BASE_URL, token="iagi_secret", httpx_args={"transport": server.transport})

    get_epochs_latest.sync(client=client)

    assert server.requests[0].headers["authorization"] == "Bearer iagi_secret"


def test_documented_error_is_parsed(server: FakeInsight) -> None:
    server.responses["/v1/epochs/latest"] = httpx2.Response(401, json={"success": False, "error": "bad key"})
    client = Client(base_url=BASE_URL, httpx_args={"transport": server.transport})

    error = get_epochs_latest.sync(client=client)

    assert isinstance(error, ErrorResponse)
    assert error.success is False


def test_unexpected_status_raises_when_asked(server: FakeInsight) -> None:
    server.responses["/v1/epochs/latest"] = httpx2.Response(503, text="down")
    client = Client(base_url=BASE_URL, raise_on_unexpected_status=True, httpx_args={"transport": server.transport})

    with pytest.raises(UnexpectedStatus) as error:
        get_epochs_latest.sync(client=client)

    assert error.value.status_code == 503
