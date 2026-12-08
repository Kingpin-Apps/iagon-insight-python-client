from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetAssetsAssetAddressesResponse200LastUpdated")


@_attrs_define
class GetAssetsAssetAddressesResponse200LastUpdated:
    """
    Attributes:
        slot_no (int | Unset):
        block_hash (str | Unset):
        block_time (str | Unset):
        as_of (str | Unset):
    """

    slot_no: int | Unset = UNSET
    block_hash: str | Unset = UNSET
    block_time: str | Unset = UNSET
    as_of: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        slot_no = self.slot_no

        block_hash = self.block_hash

        block_time = self.block_time

        as_of = self.as_of

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if slot_no is not UNSET:
            field_dict["slot_no"] = slot_no
        if block_hash is not UNSET:
            field_dict["block_hash"] = block_hash
        if block_time is not UNSET:
            field_dict["block_time"] = block_time
        if as_of is not UNSET:
            field_dict["as_of"] = as_of

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        slot_no = d.pop("slot_no", UNSET)

        block_hash = d.pop("block_hash", UNSET)

        block_time = d.pop("block_time", UNSET)

        as_of = d.pop("as_of", UNSET)

        get_assets_asset_addresses_response_200_last_updated = cls(
            slot_no=slot_no,
            block_hash=block_hash,
            block_time=block_time,
            as_of=as_of,
        )

        get_assets_asset_addresses_response_200_last_updated.additional_properties = d
        return get_assets_asset_addresses_response_200_last_updated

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
