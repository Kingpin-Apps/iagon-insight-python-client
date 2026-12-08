from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetPoolsPoolIdDelegatorsListResponse200DataDelegatorsItem")


@_attrs_define
class GetPoolsPoolIdDelegatorsListResponse200DataDelegatorsItem:
    """
    Attributes:
        stake_address (str | Unset):
        amount (str | Unset):
        active_epoch_no (int | Unset):
    """

    stake_address: str | Unset = UNSET
    amount: str | Unset = UNSET
    active_epoch_no: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address = self.stake_address

        amount = self.amount

        active_epoch_no = self.active_epoch_no

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stake_address is not UNSET:
            field_dict["stake_address"] = stake_address
        if amount is not UNSET:
            field_dict["amount"] = amount
        if active_epoch_no is not UNSET:
            field_dict["active_epoch_no"] = active_epoch_no

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stake_address = d.pop("stake_address", UNSET)

        amount = d.pop("amount", UNSET)

        active_epoch_no = d.pop("active_epoch_no", UNSET)

        get_pools_pool_id_delegators_list_response_200_data_delegators_item = cls(
            stake_address=stake_address,
            amount=amount,
            active_epoch_no=active_epoch_no,
        )

        get_pools_pool_id_delegators_list_response_200_data_delegators_item.additional_properties = d
        return get_pools_pool_id_delegators_list_response_200_data_delegators_item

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
