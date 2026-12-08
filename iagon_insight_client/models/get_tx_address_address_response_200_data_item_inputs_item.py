from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_tx_address_address_response_200_data_item_inputs_item_value import (
        GetTxAddressAddressResponse200DataItemInputsItemValue,
    )


T = TypeVar("T", bound="GetTxAddressAddressResponse200DataItemInputsItem")


@_attrs_define
class GetTxAddressAddressResponse200DataItemInputsItem:
    """
    Attributes:
        tx_hash (str | Unset):
        output_index (int | Unset):
        address (str | Unset):
        value (GetTxAddressAddressResponse200DataItemInputsItemValue | Unset):
    """

    tx_hash: str | Unset = UNSET
    output_index: int | Unset = UNSET
    address: str | Unset = UNSET
    value: GetTxAddressAddressResponse200DataItemInputsItemValue | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        output_index = self.output_index

        address = self.address

        value: dict[str, Any] | Unset = UNSET
        if not isinstance(self.value, Unset):
            value = self.value.to_dict()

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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_tx_address_address_response_200_data_item_inputs_item_value import (
            GetTxAddressAddressResponse200DataItemInputsItemValue,
        )

        d = dict(src_dict)
        tx_hash = d.pop("tx_hash", UNSET)

        output_index = d.pop("output_index", UNSET)

        address = d.pop("address", UNSET)

        _value = d.pop("value", UNSET)
        value: GetTxAddressAddressResponse200DataItemInputsItemValue | Unset
        if isinstance(_value, Unset):
            value = UNSET
        else:
            value = GetTxAddressAddressResponse200DataItemInputsItemValue.from_dict(_value)

        get_tx_address_address_response_200_data_item_inputs_item = cls(
            tx_hash=tx_hash,
            output_index=output_index,
            address=address,
            value=value,
        )

        get_tx_address_address_response_200_data_item_inputs_item.additional_properties = d
        return get_tx_address_address_response_200_data_item_inputs_item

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
