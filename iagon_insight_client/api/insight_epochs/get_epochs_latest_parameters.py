from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_epochs_latest_parameters_response_200 import GetEpochsLatestParametersResponse200
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    cost_models: bool | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["costModels"] = cost_models

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/epochs/latest/parameters",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | GetEpochsLatestParametersResponse200 | None:
    if response.status_code == 200:
        response_200 = GetEpochsLatestParametersResponse200.from_dict(response.json())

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
) -> Response[ErrorResponse | GetEpochsLatestParametersResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    cost_models: bool | Unset = UNSET,
) -> Response[ErrorResponse | GetEpochsLatestParametersResponse200]:
    """Protocol parameters of the current epoch

    Args:
        cost_models (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetEpochsLatestParametersResponse200]
    """

    kwargs = _get_kwargs(
        cost_models=cost_models,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    cost_models: bool | Unset = UNSET,
) -> ErrorResponse | GetEpochsLatestParametersResponse200 | None:
    """Protocol parameters of the current epoch

    Args:
        cost_models (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetEpochsLatestParametersResponse200
    """

    return sync_detailed(
        client=client,
        cost_models=cost_models,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    cost_models: bool | Unset = UNSET,
) -> Response[ErrorResponse | GetEpochsLatestParametersResponse200]:
    """Protocol parameters of the current epoch

    Args:
        cost_models (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetEpochsLatestParametersResponse200]
    """

    kwargs = _get_kwargs(
        cost_models=cost_models,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    cost_models: bool | Unset = UNSET,
) -> ErrorResponse | GetEpochsLatestParametersResponse200 | None:
    """Protocol parameters of the current epoch

    Args:
        cost_models (bool | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetEpochsLatestParametersResponse200
    """

    return (
        await asyncio_detailed(
            client=client,
            cost_models=cost_models,
        )
    ).parsed
