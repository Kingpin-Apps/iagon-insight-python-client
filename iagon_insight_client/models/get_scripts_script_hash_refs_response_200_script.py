from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetScriptsScriptHashRefsResponse200Script")


@_attrs_define
class GetScriptsScriptHashRefsResponse200Script:
    """
    Attributes:
        script_hash (str | Unset):
        type_ (str | Unset):
        size (int | Unset):
    """

    script_hash: str | Unset = UNSET
    type_: str | Unset = UNSET
    size: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        script_hash = self.script_hash

        type_ = self.type_

        size = self.size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if script_hash is not UNSET:
            field_dict["script_hash"] = script_hash
        if type_ is not UNSET:
            field_dict["type"] = type_
        if size is not UNSET:
            field_dict["size"] = size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        script_hash = d.pop("script_hash", UNSET)

        type_ = d.pop("type", UNSET)

        size = d.pop("size", UNSET)

        get_scripts_script_hash_refs_response_200_script = cls(
            script_hash=script_hash,
            type_=type_,
            size=size,
        )

        get_scripts_script_hash_refs_response_200_script.additional_properties = d
        return get_scripts_script_hash_refs_response_200_script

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
