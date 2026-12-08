from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetGenesisResponse200Data")


@_attrs_define
class GetGenesisResponse200Data:
    """
    Attributes:
        network_magic (int | Unset):
        network_id (str | Unset):
        system_start (str | Unset):
        epoch_length (int | Unset):
        slot_length (int | Unset):
        slots_per_kes_period (int | Unset):
        max_kes_evolutions (int | Unset):
        security_param (int | Unset):
        active_slots_coefficient (float | Unset):
        update_quorum (int | Unset):
        max_lovelace_supply (str | Unset):
    """

    network_magic: int | Unset = UNSET
    network_id: str | Unset = UNSET
    system_start: str | Unset = UNSET
    epoch_length: int | Unset = UNSET
    slot_length: int | Unset = UNSET
    slots_per_kes_period: int | Unset = UNSET
    max_kes_evolutions: int | Unset = UNSET
    security_param: int | Unset = UNSET
    active_slots_coefficient: float | Unset = UNSET
    update_quorum: int | Unset = UNSET
    max_lovelace_supply: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        network_magic = self.network_magic

        network_id = self.network_id

        system_start = self.system_start

        epoch_length = self.epoch_length

        slot_length = self.slot_length

        slots_per_kes_period = self.slots_per_kes_period

        max_kes_evolutions = self.max_kes_evolutions

        security_param = self.security_param

        active_slots_coefficient = self.active_slots_coefficient

        update_quorum = self.update_quorum

        max_lovelace_supply = self.max_lovelace_supply

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if network_magic is not UNSET:
            field_dict["network_magic"] = network_magic
        if network_id is not UNSET:
            field_dict["network_id"] = network_id
        if system_start is not UNSET:
            field_dict["system_start"] = system_start
        if epoch_length is not UNSET:
            field_dict["epoch_length"] = epoch_length
        if slot_length is not UNSET:
            field_dict["slot_length"] = slot_length
        if slots_per_kes_period is not UNSET:
            field_dict["slots_per_kes_period"] = slots_per_kes_period
        if max_kes_evolutions is not UNSET:
            field_dict["max_kes_evolutions"] = max_kes_evolutions
        if security_param is not UNSET:
            field_dict["security_param"] = security_param
        if active_slots_coefficient is not UNSET:
            field_dict["active_slots_coefficient"] = active_slots_coefficient
        if update_quorum is not UNSET:
            field_dict["update_quorum"] = update_quorum
        if max_lovelace_supply is not UNSET:
            field_dict["max_lovelace_supply"] = max_lovelace_supply

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        network_magic = d.pop("network_magic", UNSET)

        network_id = d.pop("network_id", UNSET)

        system_start = d.pop("system_start", UNSET)

        epoch_length = d.pop("epoch_length", UNSET)

        slot_length = d.pop("slot_length", UNSET)

        slots_per_kes_period = d.pop("slots_per_kes_period", UNSET)

        max_kes_evolutions = d.pop("max_kes_evolutions", UNSET)

        security_param = d.pop("security_param", UNSET)

        active_slots_coefficient = d.pop("active_slots_coefficient", UNSET)

        update_quorum = d.pop("update_quorum", UNSET)

        max_lovelace_supply = d.pop("max_lovelace_supply", UNSET)

        get_genesis_response_200_data = cls(
            network_magic=network_magic,
            network_id=network_id,
            system_start=system_start,
            epoch_length=epoch_length,
            slot_length=slot_length,
            slots_per_kes_period=slots_per_kes_period,
            max_kes_evolutions=max_kes_evolutions,
            security_param=security_param,
            active_slots_coefficient=active_slots_coefficient,
            update_quorum=update_quorum,
            max_lovelace_supply=max_lovelace_supply,
        )

        get_genesis_response_200_data.additional_properties = d
        return get_genesis_response_200_data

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
