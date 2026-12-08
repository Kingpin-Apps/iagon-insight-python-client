from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetGovernanceDrepsResponse200DataItem")


@_attrs_define
class GetGovernanceDrepsResponse200DataItem:
    """
    Attributes:
        drep_id (str | Unset):
        has_script (bool | Unset):
        deposit (None | str | Unset):
    """

    drep_id: str | Unset = UNSET
    has_script: bool | Unset = UNSET
    deposit: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        drep_id = self.drep_id

        has_script = self.has_script

        deposit: None | str | Unset
        if isinstance(self.deposit, Unset):
            deposit = UNSET
        else:
            deposit = self.deposit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if drep_id is not UNSET:
            field_dict["drep_id"] = drep_id
        if has_script is not UNSET:
            field_dict["has_script"] = has_script
        if deposit is not UNSET:
            field_dict["deposit"] = deposit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        drep_id = d.pop("drep_id", UNSET)

        has_script = d.pop("has_script", UNSET)

        def _parse_deposit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        deposit = _parse_deposit(d.pop("deposit", UNSET))

        get_governance_dreps_response_200_data_item = cls(
            drep_id=drep_id,
            has_script=has_script,
            deposit=deposit,
        )

        get_governance_dreps_response_200_data_item.additional_properties = d
        return get_governance_dreps_response_200_data_item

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
