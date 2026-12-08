from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_network_response_200_data_stake import GetNetworkResponse200DataStake
    from ..models.get_network_response_200_data_supply import GetNetworkResponse200DataSupply


T = TypeVar("T", bound="GetNetworkResponse200Data")


@_attrs_define
class GetNetworkResponse200Data:
    """
    Attributes:
        network (str | Unset):
        epoch (int | Unset):
        supply (GetNetworkResponse200DataSupply | Unset):
        stake (GetNetworkResponse200DataStake | Unset):
    """

    network: str | Unset = UNSET
    epoch: int | Unset = UNSET
    supply: GetNetworkResponse200DataSupply | Unset = UNSET
    stake: GetNetworkResponse200DataStake | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network = self.network

        epoch = self.epoch

        supply: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supply, Unset):
            supply = self.supply.to_dict()

        stake: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stake, Unset):
            stake = self.stake.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if network is not UNSET:
            field_dict["network"] = network
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if supply is not UNSET:
            field_dict["supply"] = supply
        if stake is not UNSET:
            field_dict["stake"] = stake

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_network_response_200_data_stake import GetNetworkResponse200DataStake
        from ..models.get_network_response_200_data_supply import GetNetworkResponse200DataSupply

        d = dict(src_dict)
        network = d.pop("network", UNSET)

        epoch = d.pop("epoch", UNSET)

        _supply = d.pop("supply", UNSET)
        supply: GetNetworkResponse200DataSupply | Unset
        if isinstance(_supply, Unset):
            supply = UNSET
        else:
            supply = GetNetworkResponse200DataSupply.from_dict(_supply)

        _stake = d.pop("stake", UNSET)
        stake: GetNetworkResponse200DataStake | Unset
        if isinstance(_stake, Unset):
            stake = UNSET
        else:
            stake = GetNetworkResponse200DataStake.from_dict(_stake)

        get_network_response_200_data = cls(
            network=network,
            epoch=epoch,
            supply=supply,
            stake=stake,
        )

        get_network_response_200_data.additional_properties = d
        return get_network_response_200_data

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
