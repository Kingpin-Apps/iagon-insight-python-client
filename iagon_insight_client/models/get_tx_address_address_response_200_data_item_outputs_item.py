from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_tx_address_address_response_200_data_item_outputs_item_value import (
        GetTxAddressAddressResponse200DataItemOutputsItemValue,
    )


T = TypeVar("T", bound="GetTxAddressAddressResponse200DataItemOutputsItem")


@_attrs_define
class GetTxAddressAddressResponse200DataItemOutputsItem:
    """
    Attributes:
        output_index (int | Unset):
        address (str | Unset):
        value (GetTxAddressAddressResponse200DataItemOutputsItemValue | Unset):
        datum_hash (None | str | Unset):
        datum_type (None | str | Unset):
        inline_datum (None | str | Unset): The inline datum as CBOR hex, with cbor=true.
        script_hash (None | str | Unset):
    """

    output_index: int | Unset = UNSET
    address: str | Unset = UNSET
    value: GetTxAddressAddressResponse200DataItemOutputsItemValue | Unset = UNSET
    datum_hash: None | str | Unset = UNSET
    datum_type: None | str | Unset = UNSET
    inline_datum: None | str | Unset = UNSET
    script_hash: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        output_index = self.output_index

        address = self.address

        value: dict[str, Any] | Unset = UNSET
        if not isinstance(self.value, Unset):
            value = self.value.to_dict()

        datum_hash: None | str | Unset
        if isinstance(self.datum_hash, Unset):
            datum_hash = UNSET
        else:
            datum_hash = self.datum_hash

        datum_type: None | str | Unset
        if isinstance(self.datum_type, Unset):
            datum_type = UNSET
        else:
            datum_type = self.datum_type

        inline_datum: None | str | Unset
        if isinstance(self.inline_datum, Unset):
            inline_datum = UNSET
        else:
            inline_datum = self.inline_datum

        script_hash: None | str | Unset
        if isinstance(self.script_hash, Unset):
            script_hash = UNSET
        else:
            script_hash = self.script_hash

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if output_index is not UNSET:
            field_dict["output_index"] = output_index
        if address is not UNSET:
            field_dict["address"] = address
        if value is not UNSET:
            field_dict["value"] = value
        if datum_hash is not UNSET:
            field_dict["datum_hash"] = datum_hash
        if datum_type is not UNSET:
            field_dict["datum_type"] = datum_type
        if inline_datum is not UNSET:
            field_dict["inline_datum"] = inline_datum
        if script_hash is not UNSET:
            field_dict["script_hash"] = script_hash

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_tx_address_address_response_200_data_item_outputs_item_value import (
            GetTxAddressAddressResponse200DataItemOutputsItemValue,
        )

        d = dict(src_dict)
        output_index = d.pop("output_index", UNSET)

        address = d.pop("address", UNSET)

        _value = d.pop("value", UNSET)
        value: GetTxAddressAddressResponse200DataItemOutputsItemValue | Unset
        if isinstance(_value, Unset):
            value = UNSET
        else:
            value = GetTxAddressAddressResponse200DataItemOutputsItemValue.from_dict(_value)

        def _parse_datum_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        datum_hash = _parse_datum_hash(d.pop("datum_hash", UNSET))

        def _parse_datum_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        datum_type = _parse_datum_type(d.pop("datum_type", UNSET))

        def _parse_inline_datum(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        inline_datum = _parse_inline_datum(d.pop("inline_datum", UNSET))

        def _parse_script_hash(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        script_hash = _parse_script_hash(d.pop("script_hash", UNSET))

        get_tx_address_address_response_200_data_item_outputs_item = cls(
            output_index=output_index,
            address=address,
            value=value,
            datum_hash=datum_hash,
            datum_type=datum_type,
            inline_datum=inline_datum,
            script_hash=script_hash,
        )

        get_tx_address_address_response_200_data_item_outputs_item.additional_properties = d
        return get_tx_address_address_response_200_data_item_outputs_item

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
