from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetPoolsPoolIdMetadataResponse200Data")


@_attrs_define
class GetPoolsPoolIdMetadataResponse200Data:
    """
    Attributes:
        pool_id (str | Unset):
        name (str | Unset):
        ticker (str | Unset):
        description (str | Unset):
        homepage (str | Unset):
        extended (Any | Unset):
    """

    pool_id: str | Unset = UNSET
    name: str | Unset = UNSET
    ticker: str | Unset = UNSET
    description: str | Unset = UNSET
    homepage: str | Unset = UNSET
    extended: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id = self.pool_id

        name = self.name

        ticker = self.ticker

        description = self.description

        homepage = self.homepage

        extended = self.extended

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pool_id is not UNSET:
            field_dict["pool_id"] = pool_id
        if name is not UNSET:
            field_dict["name"] = name
        if ticker is not UNSET:
            field_dict["ticker"] = ticker
        if description is not UNSET:
            field_dict["description"] = description
        if homepage is not UNSET:
            field_dict["homepage"] = homepage
        if extended is not UNSET:
            field_dict["extended"] = extended

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pool_id = d.pop("pool_id", UNSET)

        name = d.pop("name", UNSET)

        ticker = d.pop("ticker", UNSET)

        description = d.pop("description", UNSET)

        homepage = d.pop("homepage", UNSET)

        extended = d.pop("extended", UNSET)

        get_pools_pool_id_metadata_response_200_data = cls(
            pool_id=pool_id,
            name=name,
            ticker=ticker,
            description=description,
            homepage=homepage,
            extended=extended,
        )

        get_pools_pool_id_metadata_response_200_data.additional_properties = d
        return get_pools_pool_id_metadata_response_200_data

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
