from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.get_scripts_script_hash_refs_response_200 import GetScriptsScriptHashRefsResponse200
from ...models.get_scripts_script_hash_refs_spent import GetScriptsScriptHashRefsSpent
from ...types import UNSET, Response, Unset


def _get_kwargs(
    script_hash: str,
    *,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    spent: GetScriptsScriptHashRefsSpent | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["limit"] = limit

    params["offset"] = offset

    json_spent: str | Unset = UNSET
    if not isinstance(spent, Unset):
        json_spent = spent.value

    params["spent"] = json_spent

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/scripts/{script_hash}/refs".format(
            script_hash=quote(str(script_hash), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ErrorResponse | GetScriptsScriptHashRefsResponse200 | None:
    if response.status_code == 200:
        response_200 = GetScriptsScriptHashRefsResponse200.from_dict(response.json())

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
) -> Response[ErrorResponse | GetScriptsScriptHashRefsResponse200]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    script_hash: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    spent: GetScriptsScriptHashRefsSpent | Unset = UNSET,
) -> Response[ErrorResponse | GetScriptsScriptHashRefsResponse200]:
    """Outputs carrying the script as reference script, newest first

    Args:
        script_hash (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        spent (GetScriptsScriptHashRefsSpent | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetScriptsScriptHashRefsResponse200]
    """

    kwargs = _get_kwargs(
        script_hash=script_hash,
        limit=limit,
        offset=offset,
        spent=spent,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    script_hash: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    spent: GetScriptsScriptHashRefsSpent | Unset = UNSET,
) -> ErrorResponse | GetScriptsScriptHashRefsResponse200 | None:
    """Outputs carrying the script as reference script, newest first

    Args:
        script_hash (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        spent (GetScriptsScriptHashRefsSpent | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetScriptsScriptHashRefsResponse200
    """

    return sync_detailed(
        script_hash=script_hash,
        client=client,
        limit=limit,
        offset=offset,
        spent=spent,
    ).parsed


async def asyncio_detailed(
    script_hash: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    spent: GetScriptsScriptHashRefsSpent | Unset = UNSET,
) -> Response[ErrorResponse | GetScriptsScriptHashRefsResponse200]:
    """Outputs carrying the script as reference script, newest first

    Args:
        script_hash (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        spent (GetScriptsScriptHashRefsSpent | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | GetScriptsScriptHashRefsResponse200]
    """

    kwargs = _get_kwargs(
        script_hash=script_hash,
        limit=limit,
        offset=offset,
        spent=spent,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    script_hash: str,
    *,
    client: AuthenticatedClient | Client,
    limit: int | Unset = 100,
    offset: int | Unset = 0,
    spent: GetScriptsScriptHashRefsSpent | Unset = UNSET,
) -> ErrorResponse | GetScriptsScriptHashRefsResponse200 | None:
    """Outputs carrying the script as reference script, newest first

    Args:
        script_hash (str):
        limit (int | Unset):  Default: 100.
        offset (int | Unset):  Default: 0.
        spent (GetScriptsScriptHashRefsSpent | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | GetScriptsScriptHashRefsResponse200
    """

    return (
        await asyncio_detailed(
            script_hash=script_hash,
            client=client,
            limit=limit,
            offset=offset,
            spent=spent,
        )
    ).parsed
