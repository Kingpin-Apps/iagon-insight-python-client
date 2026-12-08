from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetOutputsAddressAddressResponse200DataItemSpentByType0")


@_attrs_define
class GetOutputsAddressAddressResponse200DataItemSpentByType0:
    """
    Attributes:
        tx_hash (str | Unset):
        slot_no (int | Unset):
    """

    tx_hash: str | Unset = UNSET
    slot_no: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        slot_no = self.slot_no

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if slot_no is not UNSET:
            field_dict["slot_no"] = slot_no

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("tx_hash", UNSET)

        slot_no = d.pop("slot_no", UNSET)

        get_outputs_address_address_response_200_data_item_spent_by_type_0 = cls(
            tx_hash=tx_hash,
            slot_no=slot_no,
        )

        get_outputs_address_address_response_200_data_item_spent_by_type_0.additional_properties = d
        return get_outputs_address_address_response_200_data_item_spent_by_type_0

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
