from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_accounts_stake_address_registrations_order import GetAccountsStakeAddressRegistrationsOrder
from ...models.get_accounts_stake_address_registrations_response_200 import (
    GetAccountsStakeAddressRegistrationsResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    stake_address: str,
    *,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    order: GetAccountsStakeAddressRegistrationsOrder | Unset = GetAccountsStakeAddressRegistrationsOrder.DESC,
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
        "url": "/v1/accounts/{stake_address}/registrations".format(
            stake_address=quote(str(stake_address), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | GetAccountsStakeAddressRegistrationsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAccountsStakeAddressRegistrationsResponse200.from_dict(response.json())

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
) -> Response[ErrorResponse | GetAccountsStakeAddressRegistrationsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    order: GetAccountsStakeAddressRegistrationsOrder | Unset = GetAccountsStakeAddressRegistrationsOrder.DESC,
) -> Response[ErrorResponse | GetAccountsStakeAddressRegistrationsResponse200]:
    """Registrations and deregistrations

    Args:
        stake_address (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        order (GetAccountsStakeAddressRegistrationsOrder | Unset):  Default:
            GetAccountsStakeAddressRegistrationsOrder.DESC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetAccountsStakeAddressRegistrationsResponse200]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        limit=limit,
        offset=offset,
        order=order,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    order: GetAccountsStakeAddressRegistrationsOrder | Unset = GetAccountsStakeAddressRegistrationsOrder.DESC,
) -> ErrorResponse | GetAccountsStakeAddressRegistrationsResponse200 | None:
    """Registrations and deregistrations

    Args:
        stake_address (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        order (GetAccountsStakeAddressRegistrationsOrder | Unset):  Default:
            GetAccountsStakeAddressRegistrationsOrder.DESC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetAccountsStakeAddressRegistrationsResponse200
    """

    return sync_detailed(
        stake_address=stake_address,
        client=client,
        limit=limit,
        offset=offset,
        order=order,
    ).parsed


async def asyncio_detailed(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    order: GetAccountsStakeAddressRegistrationsOrder | Unset = GetAccountsStakeAddressRegistrationsOrder.DESC,
) -> Response[ErrorResponse | GetAccountsStakeAddressRegistrationsResponse200]:
    """Registrations and deregistrations

    Args:
        stake_address (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        order (GetAccountsStakeAddressRegistrationsOrder | Unset):  Default:
            GetAccountsStakeAddressRegistrationsOrder.DESC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetAccountsStakeAddressRegistrationsResponse200]
    """

    kwargs = _get_kwargs(
        stake_address=stake_address,
        limit=limit,
        offset=offset,
        order=order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    stake_address: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    order: GetAccountsStakeAddressRegistrationsOrder | Unset = GetAccountsStakeAddressRegistrationsOrder.DESC,
) -> ErrorResponse | GetAccountsStakeAddressRegistrationsResponse200 | None:
    """Registrations and deregistrations

    Args:
        stake_address (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        order (GetAccountsStakeAddressRegistrationsOrder | Unset):  Default:
            GetAccountsStakeAddressRegistrationsOrder.DESC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetAccountsStakeAddressRegistrationsResponse200
    """

    return (
        await asyncio_detailed(
            stake_address=stake_address,
            client=client,
            limit=limit,
            offset=offset,
            order=order,
        )
    ).parsed
