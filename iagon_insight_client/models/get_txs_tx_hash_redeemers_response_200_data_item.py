from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetTxsTxHashRedeemersResponse200DataItem")


@_attrs_define
class GetTxsTxHashRedeemersResponse200DataItem:
    """
    Attributes:
        purpose (str | Unset):
        index (int | Unset):
        unit_mem (int | Unset):
        unit_steps (int | Unset):
        script_hash (str | Unset):
        data (Any | Unset): Free-form JSON from the ledger (datum, redeemer, metadata, native script). Decoded as
            LedgerJSON, with numbers kept exact.
    """

    purpose: str | Unset = UNSET
    index: int | Unset = UNSET
    unit_mem: int | Unset = UNSET
    unit_steps: int | Unset = UNSET
    script_hash: str | Unset = UNSET
    data: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        purpose = self.purpose

        index = self.index

        unit_mem = self.unit_mem

        unit_steps = self.unit_steps

        script_hash = self.script_hash

        data = self.data

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if purpose is not UNSET:
            field_dict["purpose"] = purpose
        if index is not UNSET:
            field_dict["index"] = index
        if unit_mem is not UNSET:
            field_dict["unit_mem"] = unit_mem
        if unit_steps is not UNSET:
            field_dict["unit_steps"] = unit_steps
        if script_hash is not UNSET:
            field_dict["script_hash"] = script_hash
        if data is not UNSET:
            field_dict["data"] = data

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        purpose = d.pop("purpose", UNSET)

        index = d.pop("index", UNSET)

        unit_mem = d.pop("unit_mem", UNSET)

        unit_steps = d.pop("unit_steps", UNSET)

        script_hash = d.pop("script_hash", UNSET)

        data = d.pop("data", UNSET)

        get_txs_tx_hash_redeemers_response_200_data_item = cls(
            purpose=purpose,
            index=index,
            unit_mem=unit_mem,
            unit_steps=unit_steps,
            script_hash=script_hash,
            data=data,
        )

        get_txs_tx_hash_redeemers_response_200_data_item.additional_properties = d
        return get_txs_tx_hash_redeemers_response_200_data_item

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
