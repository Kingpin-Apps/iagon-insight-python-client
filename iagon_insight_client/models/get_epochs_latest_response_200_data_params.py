from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetEpochsLatestResponse200DataParams")


@_attrs_define
class GetEpochsLatestResponse200DataParams:
    """
    Attributes:
        epoch_length (int | Unset):
        slot_length (int | Unset):
    """

    epoch_length: int | Unset = UNSET
    slot_length: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch_length = self.epoch_length

        slot_length = self.slot_length

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if epoch_length is not UNSET:
            field_dict["epoch_length"] = epoch_length
        if slot_length is not UNSET:
            field_dict["slot_length"] = slot_length

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        epoch_length = d.pop("epoch_length", UNSET)

        slot_length = d.pop("slot_length", UNSET)

        get_epochs_latest_response_200_data_params = cls(
            epoch_length=epoch_length,
            slot_length=slot_length,
        )

        get_epochs_latest_response_200_data_params.additional_properties = d
        return get_epochs_latest_response_200_data_params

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
