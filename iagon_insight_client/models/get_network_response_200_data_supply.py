from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetNetworkResponse200DataSupply")


@_attrs_define
class GetNetworkResponse200DataSupply:
    """
    Attributes:
        max_ (str | Unset):
        total (str | Unset):
        circulating (str | Unset):
        treasury (str | Unset):
        reserves (str | Unset):
        rewards (str | Unset):
        deposits (str | Unset):
        fees (str | Unset):
    """

    max_: str | Unset = UNSET
    total: str | Unset = UNSET
    circulating: str | Unset = UNSET
    treasury: str | Unset = UNSET
    reserves: str | Unset = UNSET
    rewards: str | Unset = UNSET
    deposits: str | Unset = UNSET
    fees: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        max_ = self.max_

        total = self.total

        circulating = self.circulating

        treasury = self.treasury

        reserves = self.reserves

        rewards = self.rewards

        deposits = self.deposits

        fees = self.fees

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if max_ is not UNSET:
            field_dict["max"] = max_
        if total is not UNSET:
            field_dict["total"] = total
        if circulating is not UNSET:
            field_dict["circulating"] = circulating
        if treasury is not UNSET:
            field_dict["treasury"] = treasury
        if reserves is not UNSET:
            field_dict["reserves"] = reserves
        if rewards is not UNSET:
            field_dict["rewards"] = rewards
        if deposits is not UNSET:
            field_dict["deposits"] = deposits
        if fees is not UNSET:
            field_dict["fees"] = fees

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        max_ = d.pop("max", UNSET)

        total = d.pop("total", UNSET)

        circulating = d.pop("circulating", UNSET)

        treasury = d.pop("treasury", UNSET)

        reserves = d.pop("reserves", UNSET)

        rewards = d.pop("rewards", UNSET)

        deposits = d.pop("deposits", UNSET)

        fees = d.pop("fees", UNSET)

        get_network_response_200_data_supply = cls(
            max_=max_,
            total=total,
            circulating=circulating,
            treasury=treasury,
            reserves=reserves,
            rewards=rewards,
            deposits=deposits,
            fees=fees,
        )

        get_network_response_200_data_supply.additional_properties = d
        return get_network_response_200_data_supply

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
