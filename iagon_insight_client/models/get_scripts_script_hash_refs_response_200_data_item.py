from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_scripts_script_hash_refs_response_200_data_item_created_at import (
        GetScriptsScriptHashRefsResponse200DataItemCreatedAt,
    )
    from ..models.get_scripts_script_hash_refs_response_200_data_item_value import (
        GetScriptsScriptHashRefsResponse200DataItemValue,
    )


T = TypeVar("T", bound="GetScriptsScriptHashRefsResponse200DataItem")


@_attrs_define
class GetScriptsScriptHashRefsResponse200DataItem:
    """
    Attributes:
        tx_hash (str | Unset):
        output_index (int | Unset):
        address (str | Unset):
        value (GetScriptsScriptHashRefsResponse200DataItemValue | Unset):
        created_at (GetScriptsScriptHashRefsResponse200DataItemCreatedAt | Unset):
        spent_by (Any | Unset):
    """

    tx_hash: str | Unset = UNSET
    output_index: int | Unset = UNSET
    address: str | Unset = UNSET
    value: GetScriptsScriptHashRefsResponse200DataItemValue | Unset = UNSET
    created_at: GetScriptsScriptHashRefsResponse200DataItemCreatedAt | Unset = UNSET
    spent_by: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        output_index = self.output_index

        address = self.address

        value: dict[str, Any] | Unset = UNSET
        if not isinstance(self.value, Unset):
            value = self.value.to_dict()

        created_at: dict[str, Any] | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.to_dict()

        spent_by = self.spent_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if output_index is not UNSET:
            field_dict["output_index"] = output_index
        if address is not UNSET:
            field_dict["address"] = address
        if value is not UNSET:
            field_dict["value"] = value
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if spent_by is not UNSET:
            field_dict["spent_by"] = spent_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_scripts_script_hash_refs_response_200_data_item_created_at import (
            GetScriptsScriptHashRefsResponse200DataItemCreatedAt,
        )
        from ..models.get_scripts_script_hash_refs_response_200_data_item_value import (
            GetScriptsScriptHashRefsResponse200DataItemValue,
        )

        d = dict(src_dict)
        tx_hash = d.pop("tx_hash", UNSET)

        output_index = d.pop("output_index", UNSET)

        address = d.pop("address", UNSET)

        _value = d.pop("value", UNSET)
        value: GetScriptsScriptHashRefsResponse200DataItemValue | Unset
        if isinstance(_value, Unset):
            value = UNSET
        else:
            value = GetScriptsScriptHashRefsResponse200DataItemValue.from_dict(_value)

        _created_at = d.pop("created_at", UNSET)
        created_at: GetScriptsScriptHashRefsResponse200DataItemCreatedAt | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = GetScriptsScriptHashRefsResponse200DataItemCreatedAt.from_dict(_created_at)

        spent_by = d.pop("spent_by", UNSET)

        get_scripts_script_hash_refs_response_200_data_item = cls(
            tx_hash=tx_hash,
            output_index=output_index,
            address=address,
            value=value,
            created_at=created_at,
            spent_by=spent_by,
        )

        get_scripts_script_hash_refs_response_200_data_item.additional_properties = d
        return get_scripts_script_hash_refs_response_200_data_item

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
