from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_utxos_policy_policy_id_response_200 import GetUtxosPolicyPolicyIdResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    policy_id: str,
    *,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    asset_name: str | Unset = UNSET,
    group_by_policy: bool | Unset = UNSET,
    cbor: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    params["assetName"] = asset_name

    params["groupByPolicy"] = group_by_policy

    params["cbor"] = cbor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/utxos/policy/{policy_id}".format(
            policy_id=quote(str(policy_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | GetUtxosPolicyPolicyIdResponse200 | None:
    if response.status_code == 200:
        response_200 = GetUtxosPolicyPolicyIdResponse200.from_dict(response.json())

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
) -> Response[ErrorResponse | GetUtxosPolicyPolicyIdResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    asset_name: str | Unset = UNSET,
    group_by_policy: bool | Unset = UNSET,
    cbor: bool | Unset = UNSET,
) -> Response[ErrorResponse | GetUtxosPolicyPolicyIdResponse200]:
    """UTxOs holding any asset of a policy, at any address, newest first. A heavy walk, priced as one; a
    page that takes over 10s answers 422, narrow it with assetName

    Args:
        policy_id (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        asset_name (str | Unset):
        group_by_policy (bool | Unset):
        cbor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetUtxosPolicyPolicyIdResponse200]
    """

    kwargs = _get_kwargs(
        policy_id=policy_id,
        limit=limit,
        offset=offset,
        asset_name=asset_name,
        group_by_policy=group_by_policy,
        cbor=cbor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    asset_name: str | Unset = UNSET,
    group_by_policy: bool | Unset = UNSET,
    cbor: bool | Unset = UNSET,
) -> ErrorResponse | GetUtxosPolicyPolicyIdResponse200 | None:
    """UTxOs holding any asset of a policy, at any address, newest first. A heavy walk, priced as one; a
    page that takes over 10s answers 422, narrow it with assetName

    Args:
        policy_id (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        asset_name (str | Unset):
        group_by_policy (bool | Unset):
        cbor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetUtxosPolicyPolicyIdResponse200
    """

    return sync_detailed(
        policy_id=policy_id,
        client=client,
        limit=limit,
        offset=offset,
        asset_name=asset_name,
        group_by_policy=group_by_policy,
        cbor=cbor,
    ).parsed


async def asyncio_detailed(
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    asset_name: str | Unset = UNSET,
    group_by_policy: bool | Unset = UNSET,
    cbor: bool | Unset = UNSET,
) -> Response[ErrorResponse | GetUtxosPolicyPolicyIdResponse200]:
    """UTxOs holding any asset of a policy, at any address, newest first. A heavy walk, priced as one; a
    page that takes over 10s answers 422, narrow it with assetName

    Args:
        policy_id (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        asset_name (str | Unset):
        group_by_policy (bool | Unset):
        cbor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetUtxosPolicyPolicyIdResponse200]
    """

    kwargs = _get_kwargs(
        policy_id=policy_id,
        limit=limit,
        offset=offset,
        asset_name=asset_name,
        group_by_policy=group_by_policy,
        cbor=cbor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    policy_id: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    asset_name: str | Unset = UNSET,
    group_by_policy: bool | Unset = UNSET,
    cbor: bool | Unset = UNSET,
) -> ErrorResponse | GetUtxosPolicyPolicyIdResponse200 | None:
    """UTxOs holding any asset of a policy, at any address, newest first. A heavy walk, priced as one; a
    page that takes over 10s answers 422, narrow it with assetName

    Args:
        policy_id (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        asset_name (str | Unset):
        group_by_policy (bool | Unset):
        cbor (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetUtxosPolicyPolicyIdResponse200
    """

    return (
        await asyncio_detailed(
            policy_id=policy_id,
            client=client,
            limit=limit,
            offset=offset,
            asset_name=asset_name,
            group_by_policy=group_by_policy,
            cbor=cbor,
        )
    ).parsed
