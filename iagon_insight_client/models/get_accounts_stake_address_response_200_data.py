from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetAccountsStakeAddressResponse200Data")


@_attrs_define
class GetAccountsStakeAddressResponse200Data:
    """
    Attributes:
        stake_address (str | Unset):
        active (bool | Unset):
        active_epoch (int | Unset):
        active_stake (str | Unset):
        rewards_sum (str | Unset):
        withdrawn_rewards (str | Unset):
        available_rewards (str | Unset):
        pool_id (str | Unset):
        drep_id (str | Unset):
    """

    stake_address: str | Unset = UNSET
    active: bool | Unset = UNSET
    active_epoch: int | Unset = UNSET
    active_stake: str | Unset = UNSET
    rewards_sum: str | Unset = UNSET
    withdrawn_rewards: str | Unset = UNSET
    available_rewards: str | Unset = UNSET
    pool_id: str | Unset = UNSET
    drep_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stake_address = self.stake_address

        active = self.active

        active_epoch = self.active_epoch

        active_stake = self.active_stake

        rewards_sum = self.rewards_sum

        withdrawn_rewards = self.withdrawn_rewards

        available_rewards = self.available_rewards

        pool_id = self.pool_id

        drep_id = self.drep_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if stake_address is not UNSET:
            field_dict["stake_address"] = stake_address
        if active is not UNSET:
            field_dict["active"] = active
        if active_epoch is not UNSET:
            field_dict["active_epoch"] = active_epoch
        if active_stake is not UNSET:
            field_dict["active_stake"] = active_stake
        if rewards_sum is not UNSET:
            field_dict["rewards_sum"] = rewards_sum
        if withdrawn_rewards is not UNSET:
            field_dict["withdrawn_rewards"] = withdrawn_rewards
        if available_rewards is not UNSET:
            field_dict["available_rewards"] = available_rewards
        if pool_id is not UNSET:
            field_dict["pool_id"] = pool_id
        if drep_id is not UNSET:
            field_dict["drep_id"] = drep_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stake_address = d.pop("stake_address", UNSET)

        active = d.pop("active", UNSET)

        active_epoch = d.pop("active_epoch", UNSET)

        active_stake = d.pop("active_stake", UNSET)

        rewards_sum = d.pop("rewards_sum", UNSET)

        withdrawn_rewards = d.pop("withdrawn_rewards", UNSET)

        available_rewards = d.pop("available_rewards", UNSET)

        pool_id = d.pop("pool_id", UNSET)

        drep_id = d.pop("drep_id", UNSET)

        get_accounts_stake_address_response_200_data = cls(
            stake_address=stake_address,
            active=active,
            active_epoch=active_epoch,
            active_stake=active_stake,
            rewards_sum=rewards_sum,
            withdrawn_rewards=withdrawn_rewards,
            available_rewards=available_rewards,
            pool_id=pool_id,
            drep_id=drep_id,
        )

        get_accounts_stake_address_response_200_data.additional_properties = d
        return get_accounts_stake_address_response_200_data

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
