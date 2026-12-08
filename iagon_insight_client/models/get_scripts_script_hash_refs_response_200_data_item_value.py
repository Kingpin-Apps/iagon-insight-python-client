from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetScriptsScriptHashRefsResponse200DataItemValue")


@_attrs_define
class GetScriptsScriptHashRefsResponse200DataItemValue:
    """
    Attributes:
        lovelace (int | Unset): An unsigned ledger amount (0...2^64-1). Decoded as Swift.UInt64.
    """

    lovelace: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lovelace = self.lovelace

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if lovelace is not UNSET:
            field_dict["lovelace"] = lovelace

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        lovelace = d.pop("lovelace", UNSET)

        get_scripts_script_hash_refs_response_200_data_item_value = cls(
            lovelace=lovelace,
        )

        get_scripts_script_hash_refs_response_200_data_item_value.additional_properties = d
        return get_scripts_script_hash_refs_response_200_data_item_value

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
