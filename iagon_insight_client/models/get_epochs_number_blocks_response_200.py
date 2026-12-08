from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_epochs_number_blocks_response_200_pagination import GetEpochsNumberBlocksResponse200Pagination


T = TypeVar("T", bound="GetEpochsNumberBlocksResponse200")


@_attrs_define
class GetEpochsNumberBlocksResponse200:
    """
    Attributes:
        success (bool | Unset):
        data (list[str] | Unset):
        pagination (GetEpochsNumberBlocksResponse200Pagination | Unset):
    """

    success: bool | Unset = UNSET
    data: list[str] | Unset = UNSET
    pagination: GetEpochsNumberBlocksResponse200Pagination | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        data: list[str] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data

        pagination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if success is not UNSET:
            field_dict["success"] = success
        if data is not UNSET:
            field_dict["data"] = data
        if pagination is not UNSET:
            field_dict["pagination"] = pagination

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_epochs_number_blocks_response_200_pagination import GetEpochsNumberBlocksResponse200Pagination

        d = dict(src_dict)
        success = d.pop("success", UNSET)

        data = cast(list[str], d.pop("data", UNSET))

        _pagination = d.pop("pagination", UNSET)
        pagination: GetEpochsNumberBlocksResponse200Pagination | Unset
        if isinstance(_pagination, Unset):
            pagination = UNSET
        else:
            pagination = GetEpochsNumberBlocksResponse200Pagination.from_dict(_pagination)

        get_epochs_number_blocks_response_200 = cls(
            success=success,
            data=data,
            pagination=pagination,
        )

        get_epochs_number_blocks_response_200.additional_properties = d
        return get_epochs_number_blocks_response_200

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
