from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_governance_proposals_order import GetGovernanceProposalsOrder
from ...models.get_governance_proposals_response_200 import GetGovernanceProposalsResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    order: GetGovernanceProposalsOrder | Unset = GetGovernanceProposalsOrder.DESC,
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
        "url": "/v1/governance/proposals",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | GetGovernanceProposalsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetGovernanceProposalsResponse200.from_dict(response.json())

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
) -> Response[ErrorResponse | GetGovernanceProposalsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    order: GetGovernanceProposalsOrder | Unset = GetGovernanceProposalsOrder.DESC,
) -> Response[ErrorResponse | GetGovernanceProposalsResponse200]:
    """Governance proposals, with their CIP-129 id and anchor hash

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        order (GetGovernanceProposalsOrder | Unset):  Default: GetGovernanceProposalsOrder.DESC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetGovernanceProposalsResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
        order=order,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    order: GetGovernanceProposalsOrder | Unset = GetGovernanceProposalsOrder.DESC,
) -> ErrorResponse | GetGovernanceProposalsResponse200 | None:
    """Governance proposals, with their CIP-129 id and anchor hash

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        order (GetGovernanceProposalsOrder | Unset):  Default: GetGovernanceProposalsOrder.DESC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetGovernanceProposalsResponse200
    """

    return sync_detailed(
        client=client,
        limit=limit,
        offset=offset,
        order=order,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    order: GetGovernanceProposalsOrder | Unset = GetGovernanceProposalsOrder.DESC,
) -> Response[ErrorResponse | GetGovernanceProposalsResponse200]:
    """Governance proposals, with their CIP-129 id and anchor hash

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        order (GetGovernanceProposalsOrder | Unset):  Default: GetGovernanceProposalsOrder.DESC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetGovernanceProposalsResponse200]
    """

    kwargs = _get_kwargs(
        limit=limit,
        offset=offset,
        order=order,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 20,
    offset: int | Unset = 0,
    order: GetGovernanceProposalsOrder | Unset = GetGovernanceProposalsOrder.DESC,
) -> ErrorResponse | GetGovernanceProposalsResponse200 | None:
    """Governance proposals, with their CIP-129 id and anchor hash

    Args:
        limit (int | Unset):  Default: 20.
        offset (int | Unset):  Default: 0.
        order (GetGovernanceProposalsOrder | Unset):  Default: GetGovernanceProposalsOrder.DESC.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetGovernanceProposalsResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            limit=limit,
            offset=offset,
            order=order,
        )
    ).parsed
