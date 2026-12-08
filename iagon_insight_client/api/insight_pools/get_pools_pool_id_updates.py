from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_pools_pool_id_updates_order import GetPoolsPoolIdUpdatesOrder
from ...models.get_pools_pool_id_updates_response_200 import GetPoolsPoolIdUpdatesResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    pool_id: str,
    *,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    order: GetPoolsPoolIdUpdatesOrder | Unset = GetPoolsPoolIdUpdatesOrder.DESC,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order.value

    params["order"] = json_order

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/pools/{pool_id}/updates".format(
            pool_id=quote(str(pool_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | GetPoolsPoolIdUpdatesResponse200 | None:
    if response.status_code == 200:
        response_200 = GetPoolsPoolIdUpdatesResponse200.from_dict(response.json())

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
) -> Response[ErrorResponse | GetPoolsPoolIdUpdatesResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    order: GetPoolsPoolIdUpdatesOrder | Unset = GetPoolsPoolIdUpdatesOrder.DESC,
) -> Response[ErrorResponse | GetPoolsPoolIdUpdatesResponse200]:
    """Registrations and retirements of a pool

    Args:
        pool_id (str):
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        order (GetPoolsPoolIdUpdatesOrder | Unset):  Default: GetPoolsPoolIdUpdatesOrder.DESC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetPoolsPoolIdUpdatesResponse200]
    """

    kwargs = _get_kwargs(
        pool_id=pool_id,
        limit=limit,
        offset=offset,
        order=order,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    order: GetPoolsPoolIdUpdatesOrder | Unset = GetPoolsPoolIdUpdatesOrder.DESC,
) -> ErrorResponse | GetPoolsPoolIdUpdatesResponse200 | None:
    """Registrations and retirements of a pool

    Args:
        pool_id (str):
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        order (GetPoolsPoolIdUpdatesOrder | Unset):  Default: GetPoolsPoolIdUpdatesOrder.DESC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetPoolsPoolIdUpdatesResponse200
    """

    return sync_detailed(
        pool_id=pool_id,
        client=client,
        limit=limit,
        offset=offset,
        order=order,
    ).parsed


async def asyncio_detailed(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    order: GetPoolsPoolIdUpdatesOrder | Unset = GetPoolsPoolIdUpdatesOrder.DESC,
) -> Response[ErrorResponse | GetPoolsPoolIdUpdatesResponse200]:
    """Registrations and retirements of a pool

    Args:
        pool_id (str):
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        order (GetPoolsPoolIdUpdatesOrder | Unset):  Default: GetPoolsPoolIdUpdatesOrder.DESC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetPoolsPoolIdUpdatesResponse200]
    """

    kwargs = _get_kwargs(
        pool_id=pool_id,
        limit=limit,
        offset=offset,
        order=order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    pool_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    order: GetPoolsPoolIdUpdatesOrder | Unset = GetPoolsPoolIdUpdatesOrder.DESC,
) -> ErrorResponse | GetPoolsPoolIdUpdatesResponse200 | None:
    """Registrations and retirements of a pool

    Args:
        pool_id (str):
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        order (GetPoolsPoolIdUpdatesOrder | Unset):  Default: GetPoolsPoolIdUpdatesOrder.DESC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetPoolsPoolIdUpdatesResponse200
    """

    return (
        await asyncio_detailed(
            pool_id=pool_id,
            client=client,
            limit=limit,
            offset=offset,
            order=order,
        )
    ).parsed
