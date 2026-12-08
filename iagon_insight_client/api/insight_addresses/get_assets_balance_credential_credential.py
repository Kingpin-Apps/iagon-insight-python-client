from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_assets_balance_credential_credential_response_200 import (
    GetAssetsBalanceCredentialCredentialResponse200,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    credential: str,
    *,
    group_by_policy: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["groupByPolicy"] = group_by_policy

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/assets/balance/credential/{credential}".format(
            credential=quote(str(credential), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | GetAssetsBalanceCredentialCredentialResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAssetsBalanceCredentialCredentialResponse200.from_dict(response.json())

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
) -> Response[ErrorResponse | GetAssetsBalanceCredentialCredentialResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    credential: str,
    *,
    client: AuthenticatedClient | Client,
    group_by_policy: bool | Unset = UNSET,
) -> Response[ErrorResponse | GetAssetsBalanceCredentialCredentialResponse200]:
    """Balance of a payment credential

    Args:
        credential (str):
        group_by_policy (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetAssetsBalanceCredentialCredentialResponse200]
    """

    kwargs = _get_kwargs(
        credential=credential,
        group_by_policy=group_by_policy,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    credential: str,
    *,
    client: AuthenticatedClient | Client,
    group_by_policy: bool | Unset = UNSET,
) -> ErrorResponse | GetAssetsBalanceCredentialCredentialResponse200 | None:
    """Balance of a payment credential

    Args:
        credential (str):
        group_by_policy (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetAssetsBalanceCredentialCredentialResponse200
    """

    return sync_detailed(
        credential=credential,
        client=client,
        group_by_policy=group_by_policy,
    ).parsed


async def asyncio_detailed(
    credential: str,
    *,
    client: AuthenticatedClient | Client,
    group_by_policy: bool | Unset = UNSET,
) -> Response[ErrorResponse | GetAssetsBalanceCredentialCredentialResponse200]:
    """Balance of a payment credential

    Args:
        credential (str):
        group_by_policy (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetAssetsBalanceCredentialCredentialResponse200]
    """

    kwargs = _get_kwargs(
        credential=credential,
        group_by_policy=group_by_policy,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    credential: str,
    *,
    client: AuthenticatedClient | Client,
    group_by_policy: bool | Unset = UNSET,
) -> ErrorResponse | GetAssetsBalanceCredentialCredentialResponse200 | None:
    """Balance of a payment credential

    Args:
        credential (str):
        group_by_policy (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetAssetsBalanceCredentialCredentialResponse200
    """

    return (
        await asyncio_detailed(
            credential=credential,
            client=client,
            group_by_policy=group_by_policy,
        )
    ).parsed
