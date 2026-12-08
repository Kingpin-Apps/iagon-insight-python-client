from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetAccountsStakeAddressRewardsResponse200DataItem")


@_attrs_define
class GetAccountsStakeAddressRewardsResponse200DataItem:
    """
    Attributes:
        epoch (int | Unset):
        amount (str | Unset):
        pool_id (str | Unset):
        reward_type (str | Unset):
    """

    epoch: int | Unset = UNSET
    amount: str | Unset = UNSET
    pool_id: str | Unset = UNSET
    reward_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch = self.epoch

        amount = self.amount

        pool_id = self.pool_id

        reward_type = self.reward_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if amount is not UNSET:
            field_dict["amount"] = amount
        if pool_id is not UNSET:
            field_dict["pool_id"] = pool_id
        if reward_type is not UNSET:
            field_dict["reward_type"] = reward_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        epoch = d.pop("epoch", UNSET)

        amount = d.pop("amount", UNSET)

        pool_id = d.pop("pool_id", UNSET)

        reward_type = d.pop("reward_type", UNSET)

        get_accounts_stake_address_rewards_response_200_data_item = cls(
            epoch=epoch,
            amount=amount,
            pool_id=pool_id,
            reward_type=reward_type,
        )

        get_accounts_stake_address_rewards_response_200_data_item.additional_properties = d
        return get_accounts_stake_address_rewards_response_200_data_item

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
