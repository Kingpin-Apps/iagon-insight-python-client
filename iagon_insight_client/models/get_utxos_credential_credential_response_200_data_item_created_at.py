from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetUtxosCredentialCredentialResponse200DataItemCreatedAt")


@_attrs_define
class GetUtxosCredentialCredentialResponse200DataItemCreatedAt:
    """
    Attributes:
        slot_no (int | Unset):
        header_hash (str | Unset):
        block_no (int | Unset):
        block_time (str | Unset):
        tx_index (int | Unset):
    """

    slot_no: int | Unset = UNSET
    header_hash: str | Unset = UNSET
    block_no: int | Unset = UNSET
    block_time: str | Unset = UNSET
    tx_index: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        slot_no = self.slot_no

        header_hash = self.header_hash

        block_no = self.block_no

        block_time = self.block_time

        tx_index = self.tx_index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if slot_no is not UNSET:
            field_dict["slot_no"] = slot_no
        if header_hash is not UNSET:
            field_dict["header_hash"] = header_hash
        if block_no is not UNSET:
            field_dict["block_no"] = block_no
        if block_time is not UNSET:
            field_dict["block_time"] = block_time
        if tx_index is not UNSET:
            field_dict["tx_index"] = tx_index

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        slot_no = d.pop("slot_no", UNSET)

        header_hash = d.pop("header_hash", UNSET)

        block_no = d.pop("block_no", UNSET)

        block_time = d.pop("block_time", UNSET)

        tx_index = d.pop("tx_index", UNSET)

        get_utxos_credential_credential_response_200_data_item_created_at = cls(
            slot_no=slot_no,
            header_hash=header_hash,
            block_no=block_no,
            block_time=block_time,
            tx_index=tx_index,
        )

        get_utxos_credential_credential_response_200_data_item_created_at.additional_properties = d
        return get_utxos_credential_credential_response_200_data_item_created_at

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
