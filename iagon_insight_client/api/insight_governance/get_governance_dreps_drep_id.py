from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_governance_dreps_drep_id_response_200 import GetGovernanceDrepsDrepIdResponse200
from ...types import Response


def _get_kwargs(
    drep_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/governance/dreps/{drep_id}".format(
            drep_id=quote(str(drep_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | GetGovernanceDrepsDrepIdResponse200 | None:
    if response.status_code == 200:
        response_200 = GetGovernanceDrepsDrepIdResponse200.from_dict(response.json())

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
) -> Response[ErrorResponse | GetGovernanceDrepsDrepIdResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    drep_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | GetGovernanceDrepsDrepIdResponse200]:
    """DRep

    Args:
        drep_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetGovernanceDrepsDrepIdResponse200]
    """

    kwargs = _get_kwargs(
        drep_id=drep_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    drep_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | GetGovernanceDrepsDrepIdResponse200 | None:
    """DRep

    Args:
        drep_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetGovernanceDrepsDrepIdResponse200
    """

    return sync_detailed(
        drep_id=drep_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    drep_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorResponse | GetGovernanceDrepsDrepIdResponse200]:
    """DRep

    Args:
        drep_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetGovernanceDrepsDrepIdResponse200]
    """

    kwargs = _get_kwargs(
        drep_id=drep_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    drep_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorResponse | GetGovernanceDrepsDrepIdResponse200 | None:
    """DRep

    Args:
        drep_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetGovernanceDrepsDrepIdResponse200
    """

    return (
        await asyncio_detailed(
            drep_id=drep_id,
            client=client,
        )
    ).parsed
