from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_assets_asset_metadata_source import GetAssetsAssetMetadataSource
from ...models.get_assets_asset_response_200 import GetAssetsAssetResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    asset: str,
    *,
    metadata_source: GetAssetsAssetMetadataSource | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_metadata_source: str | Unset = UNSET
    if not isinstance(metadata_source, Unset):
        json_metadata_source = metadata_source.value

    params["metadata_source"] = json_metadata_source

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/assets/{asset}".format(
            asset=quote(str(asset), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | GetAssetsAssetResponse200 | None:
    if response.status_code == 200:
        response_200 = GetAssetsAssetResponse200.from_dict(response.json())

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
) -> Response[ErrorResponse | GetAssetsAssetResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    asset: str,
    *,
    client: AuthenticatedClient | Client,
    metadata_source: GetAssetsAssetMetadataSource | Unset = UNSET,
) -> Response[ErrorResponse | GetAssetsAssetResponse200]:
    """Asset

    Args:
        asset (str):
        metadata_source (GetAssetsAssetMetadataSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetAssetsAssetResponse200]
    """

    kwargs = _get_kwargs(
        asset=asset,
        metadata_source=metadata_source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    asset: str,
    *,
    client: AuthenticatedClient | Client,
    metadata_source: GetAssetsAssetMetadataSource | Unset = UNSET,
) -> ErrorResponse | GetAssetsAssetResponse200 | None:
    """Asset

    Args:
        asset (str):
        metadata_source (GetAssetsAssetMetadataSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetAssetsAssetResponse200
    """

    return sync_detailed(
        asset=asset,
        client=client,
        metadata_source=metadata_source,
    ).parsed


async def asyncio_detailed(
    asset: str,
    *,
    client: AuthenticatedClient | Client,
    metadata_source: GetAssetsAssetMetadataSource | Unset = UNSET,
) -> Response[ErrorResponse | GetAssetsAssetResponse200]:
    """Asset

    Args:
        asset (str):
        metadata_source (GetAssetsAssetMetadataSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetAssetsAssetResponse200]
    """

    kwargs = _get_kwargs(
        asset=asset,
        metadata_source=metadata_source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    asset: str,
    *,
    client: AuthenticatedClient | Client,
    metadata_source: GetAssetsAssetMetadataSource | Unset = UNSET,
) -> ErrorResponse | GetAssetsAssetResponse200 | None:
    """Asset

    Args:
        asset (str):
        metadata_source (GetAssetsAssetMetadataSource | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetAssetsAssetResponse200
    """

    return (
        await asyncio_detailed(
            asset=asset,
            client=client,
            metadata_source=metadata_source,
        )
    ).parsed
