from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetEpochsLatestResponse200DataNetwork")


@_attrs_define
class GetEpochsLatestResponse200DataNetwork:
    """
    Attributes:
        era (str | Unset):
        name (str | Unset):
        sync_progress (int | Unset):
    """

    era: str | Unset = UNSET
    name: str | Unset = UNSET
    sync_progress: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        era = self.era

        name = self.name

        sync_progress = self.sync_progress

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if era is not UNSET:
            field_dict["era"] = era
        if name is not UNSET:
            field_dict["name"] = name
        if sync_progress is not UNSET:
            field_dict["sync_progress"] = sync_progress

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        era = d.pop("era", UNSET)

        name = d.pop("name", UNSET)

        sync_progress = d.pop("sync_progress", UNSET)

        get_epochs_latest_response_200_data_network = cls(
            era=era,
            name=name,
            sync_progress=sync_progress,
        )

        get_epochs_latest_response_200_data_network.additional_properties = d
        return get_epochs_latest_response_200_data_network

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
