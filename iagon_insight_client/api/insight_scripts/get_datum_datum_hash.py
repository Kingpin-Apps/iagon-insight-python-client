from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_datum_datum_hash_response_200 import GetDatumDatumHashResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    datum_hash: str,
    *,
    cbor: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["cbor"] = cbor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/datum/{datum_hash}".format(
            datum_hash=quote(str(datum_hash), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | GetDatumDatumHashResponse200 | None:
    if response.status_code == 200:
        response_200 = GetDatumDatumHashResponse200.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ErrorResponse.from_dict(response.json())

        return response_402

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ErrorResponse | GetDatumDatumHashResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    datum_hash: str,
    *,
    client: AuthenticatedClient | Client,
    cbor: bool | Unset = UNSET,
) -> Response[ErrorResponse | GetDatumDatumHashResponse200]:
    """Datum

    Args:
        datum_hash (str):
        cbor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetDatumDatumHashResponse200]
    """

    kwargs = _get_kwargs(
        datum_hash=datum_hash,
        cbor=cbor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    datum_hash: str,
    *,
    client: AuthenticatedClient | Client,
    cbor: bool | Unset = UNSET,
) -> ErrorResponse | GetDatumDatumHashResponse200 | None:
    """Datum

    Args:
        datum_hash (str):
        cbor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetDatumDatumHashResponse200
    """

    return sync_detailed(
        datum_hash=datum_hash,
        client=client,
        cbor=cbor,
    ).parsed


async def asyncio_detailed(
    datum_hash: str,
    *,
    client: AuthenticatedClient | Client,
    cbor: bool | Unset = UNSET,
) -> Response[ErrorResponse | GetDatumDatumHashResponse200]:
    """Datum

    Args:
        datum_hash (str):
        cbor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetDatumDatumHashResponse200]
    """

    kwargs = _get_kwargs(
        datum_hash=datum_hash,
        cbor=cbor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    datum_hash: str,
    *,
    client: AuthenticatedClient | Client,
    cbor: bool | Unset = UNSET,
) -> ErrorResponse | GetDatumDatumHashResponse200 | None:
    """Datum

    Args:
        datum_hash (str):
        cbor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetDatumDatumHashResponse200
    """

    return (
        await asyncio_detailed(
            datum_hash=datum_hash,
            client=client,
            cbor=cbor,
        )
    ).parsed
