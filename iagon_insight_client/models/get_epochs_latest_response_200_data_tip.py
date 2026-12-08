from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetEpochsLatestResponse200DataTip")


@_attrs_define
class GetEpochsLatestResponse200DataTip:
    """
    Attributes:
        slot (int | Unset):
        epoch (int | Unset):
        epoch_slot (int | Unset):
    """

    slot: int | Unset = UNSET
    epoch: int | Unset = UNSET
    epoch_slot: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        slot = self.slot

        epoch = self.epoch

        epoch_slot = self.epoch_slot

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if slot is not UNSET:
            field_dict["slot"] = slot
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if epoch_slot is not UNSET:
            field_dict["epoch_slot"] = epoch_slot

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        slot = d.pop("slot", UNSET)

        epoch = d.pop("epoch", UNSET)

        epoch_slot = d.pop("epoch_slot", UNSET)

        get_epochs_latest_response_200_data_tip = cls(
            slot=slot,
            epoch=epoch,
            epoch_slot=epoch_slot,
        )

        get_epochs_latest_response_200_data_tip.additional_properties = d
        return get_epochs_latest_response_200_data_tip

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
