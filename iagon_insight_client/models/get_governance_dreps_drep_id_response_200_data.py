from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetGovernanceDrepsDrepIdResponse200Data")


@_attrs_define
class GetGovernanceDrepsDrepIdResponse200Data:
    """
    Attributes:
        drep_id (str | Unset):
        hex_ (str | Unset):
        has_script (bool | Unset):
        active (bool | Unset):
        deposit (str | Unset):
        voting_power (str | Unset):
        voting_power_epoch (int | Unset):
        active_until (int | Unset):
        anchor_url (str | Unset):
        delegator_count (int | Unset):
    """

    drep_id: str | Unset = UNSET
    hex_: str | Unset = UNSET
    has_script: bool | Unset = UNSET
    active: bool | Unset = UNSET
    deposit: str | Unset = UNSET
    voting_power: str | Unset = UNSET
    voting_power_epoch: int | Unset = UNSET
    active_until: int | Unset = UNSET
    anchor_url: str | Unset = UNSET
    delegator_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        drep_id = self.drep_id

        hex_ = self.hex_

        has_script = self.has_script

        active = self.active

        deposit = self.deposit

        voting_power = self.voting_power

        voting_power_epoch = self.voting_power_epoch

        active_until = self.active_until

        anchor_url = self.anchor_url

        delegator_count = self.delegator_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if drep_id is not UNSET:
            field_dict["drep_id"] = drep_id
        if hex_ is not UNSET:
            field_dict["hex"] = hex_
        if has_script is not UNSET:
            field_dict["has_script"] = has_script
        if active is not UNSET:
            field_dict["active"] = active
        if deposit is not UNSET:
            field_dict["deposit"] = deposit
        if voting_power is not UNSET:
            field_dict["voting_power"] = voting_power
        if voting_power_epoch is not UNSET:
            field_dict["voting_power_epoch"] = voting_power_epoch
        if active_until is not UNSET:
            field_dict["active_until"] = active_until
        if anchor_url is not UNSET:
            field_dict["anchor_url"] = anchor_url
        if delegator_count is not UNSET:
            field_dict["delegator_count"] = delegator_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        drep_id = d.pop("drep_id", UNSET)

        hex_ = d.pop("hex", UNSET)

        has_script = d.pop("has_script", UNSET)

        active = d.pop("active", UNSET)

        deposit = d.pop("deposit", UNSET)

        voting_power = d.pop("voting_power", UNSET)

        voting_power_epoch = d.pop("voting_power_epoch", UNSET)

        active_until = d.pop("active_until", UNSET)

        anchor_url = d.pop("anchor_url", UNSET)

        delegator_count = d.pop("delegator_count", UNSET)

        get_governance_dreps_drep_id_response_200_data = cls(
            drep_id=drep_id,
            hex_=hex_,
            has_script=has_script,
            active=active,
            deposit=deposit,
            voting_power=voting_power,
            voting_power_epoch=voting_power_epoch,
            active_until=active_until,
            anchor_url=anchor_url,
            delegator_count=delegator_count,
        )

        get_governance_dreps_drep_id_response_200_data.additional_properties = d
        return get_governance_dreps_drep_id_response_200_data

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
