from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetAccountsStakeAddressWithdrawalsResponse200DataItem")


@_attrs_define
class GetAccountsStakeAddressWithdrawalsResponse200DataItem:
    """
    Attributes:
        tx_hash (str | Unset):
        amount (str | Unset):
        block_time (str | Unset):
    """

    tx_hash: str | Unset = UNSET
    amount: str | Unset = UNSET
    block_time: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        amount = self.amount

        block_time = self.block_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if amount is not UNSET:
            field_dict["amount"] = amount
        if block_time is not UNSET:
            field_dict["block_time"] = block_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("tx_hash", UNSET)

        amount = d.pop("amount", UNSET)

        block_time = d.pop("block_time", UNSET)

        get_accounts_stake_address_withdrawals_response_200_data_item = cls(
            tx_hash=tx_hash,
            amount=amount,
            block_time=block_time,
        )

        get_accounts_stake_address_withdrawals_response_200_data_item.additional_properties = d
        return get_accounts_stake_address_withdrawals_response_200_data_item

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
