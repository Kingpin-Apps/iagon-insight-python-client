from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetAssetsAssetHistoryResponse200DataItem")


@_attrs_define
class GetAssetsAssetHistoryResponse200DataItem:
    """
    Attributes:
        action (str | Unset):
        amount (str | Unset):
        tx_hash (str | Unset):
        slot_no (int | Unset):
        block_time (str | Unset):
    """

    action: str | Unset = UNSET
    amount: str | Unset = UNSET
    tx_hash: str | Unset = UNSET
    slot_no: int | Unset = UNSET
    block_time: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        amount = self.amount

        tx_hash = self.tx_hash

        slot_no = self.slot_no

        block_time = self.block_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if action is not UNSET:
            field_dict["action"] = action
        if amount is not UNSET:
            field_dict["amount"] = amount
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if slot_no is not UNSET:
            field_dict["slot_no"] = slot_no
        if block_time is not UNSET:
            field_dict["block_time"] = block_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = d.pop("action", UNSET)

        amount = d.pop("amount", UNSET)

        tx_hash = d.pop("tx_hash", UNSET)

        slot_no = d.pop("slot_no", UNSET)

        block_time = d.pop("block_time", UNSET)

        get_assets_asset_history_response_200_data_item = cls(
            action=action,
            amount=amount,
            tx_hash=tx_hash,
            slot_no=slot_no,
            block_time=block_time,
        )

        get_assets_asset_history_response_200_data_item.additional_properties = d
        return get_assets_asset_history_response_200_data_item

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
