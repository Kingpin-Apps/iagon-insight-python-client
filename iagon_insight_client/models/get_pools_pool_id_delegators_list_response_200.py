from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_pools_pool_id_delegators_list_response_200_data import GetPoolsPoolIdDelegatorsListResponse200Data
    from ..models.get_pools_pool_id_delegators_list_response_200_pagination import (
        GetPoolsPoolIdDelegatorsListResponse200Pagination,
    )


T = TypeVar("T", bound="GetPoolsPoolIdDelegatorsListResponse200")


@_attrs_define
class GetPoolsPoolIdDelegatorsListResponse200:
    """
    Attributes:
        success (bool | Unset):
        data (GetPoolsPoolIdDelegatorsListResponse200Data | Unset):
        pagination (GetPoolsPoolIdDelegatorsListResponse200Pagination | Unset):
    """

    success: bool | Unset = UNSET
    data: GetPoolsPoolIdDelegatorsListResponse200Data | Unset = UNSET
    pagination: GetPoolsPoolIdDelegatorsListResponse200Pagination | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = self.data.to_dict()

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
        from ..models.get_pools_pool_id_delegators_list_response_200_data import (
            GetPoolsPoolIdDelegatorsListResponse200Data,
        )
        from ..models.get_pools_pool_id_delegators_list_response_200_pagination import (
            GetPoolsPoolIdDelegatorsListResponse200Pagination,
        )

        d = dict(src_dict)
        success = d.pop("success", UNSET)

        _data = d.pop("data", UNSET)
        data: GetPoolsPoolIdDelegatorsListResponse200Data | Unset
        if isinstance(_data, Unset):
            data = UNSET
        else:
            data = GetPoolsPoolIdDelegatorsListResponse200Data.from_dict(_data)

        _pagination = d.pop("pagination", UNSET)
        pagination: GetPoolsPoolIdDelegatorsListResponse200Pagination | Unset
        if isinstance(_pagination, Unset):
            pagination = UNSET
        else:
            pagination = GetPoolsPoolIdDelegatorsListResponse200Pagination.from_dict(_pagination)

        get_pools_pool_id_delegators_list_response_200 = cls(
            success=success,
            data=data,
            pagination=pagination,
        )

        get_pools_pool_id_delegators_list_response_200.additional_properties = d
        return get_pools_pool_id_delegators_list_response_200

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
