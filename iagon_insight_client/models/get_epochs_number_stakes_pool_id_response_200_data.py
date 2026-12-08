from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetEpochsNumberStakesPoolIdResponse200Data")


@_attrs_define
class GetEpochsNumberStakesPoolIdResponse200Data:
    """
    Attributes:
        pool_id (str | Unset):
        epoch_no (int | Unset):
        active_stake (str | Unset):
        delegator_count (int | Unset):
    """

    pool_id: str | Unset = UNSET
    epoch_no: int | Unset = UNSET
    active_stake: str | Unset = UNSET
    delegator_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id = self.pool_id

        epoch_no = self.epoch_no

        active_stake = self.active_stake

        delegator_count = self.delegator_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pool_id is not UNSET:
            field_dict["pool_id"] = pool_id
        if epoch_no is not UNSET:
            field_dict["epoch_no"] = epoch_no
        if active_stake is not UNSET:
            field_dict["active_stake"] = active_stake
        if delegator_count is not UNSET:
            field_dict["delegator_count"] = delegator_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pool_id = d.pop("pool_id", UNSET)

        epoch_no = d.pop("epoch_no", UNSET)

        active_stake = d.pop("active_stake", UNSET)

        delegator_count = d.pop("delegator_count", UNSET)

        get_epochs_number_stakes_pool_id_response_200_data = cls(
            pool_id=pool_id,
            epoch_no=epoch_no,
            active_stake=active_stake,
            delegator_count=delegator_count,
        )

        get_epochs_number_stakes_pool_id_response_200_data.additional_properties = d
        return get_epochs_number_stakes_pool_id_response_200_data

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
