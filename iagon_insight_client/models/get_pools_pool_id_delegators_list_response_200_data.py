from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_pools_pool_id_delegators_list_response_200_data_delegators_item import (
        GetPoolsPoolIdDelegatorsListResponse200DataDelegatorsItem,
    )


T = TypeVar("T", bound="GetPoolsPoolIdDelegatorsListResponse200Data")


@_attrs_define
class GetPoolsPoolIdDelegatorsListResponse200Data:
    """
    Attributes:
        pool_id (str | Unset):
        delegators (list[GetPoolsPoolIdDelegatorsListResponse200DataDelegatorsItem] | Unset):
    """

    pool_id: str | Unset = UNSET
    delegators: list[GetPoolsPoolIdDelegatorsListResponse200DataDelegatorsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id = self.pool_id

        delegators: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.delegators, Unset):
            delegators = []
            for delegators_item_data in self.delegators:
                delegators_item = delegators_item_data.to_dict()
                delegators.append(delegators_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pool_id is not UNSET:
            field_dict["pool_id"] = pool_id
        if delegators is not UNSET:
            field_dict["delegators"] = delegators

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_pools_pool_id_delegators_list_response_200_data_delegators_item import (
            GetPoolsPoolIdDelegatorsListResponse200DataDelegatorsItem,
        )

        d = dict(src_dict)
        pool_id = d.pop("pool_id", UNSET)

        _delegators = d.pop("delegators", UNSET)
        delegators: list[GetPoolsPoolIdDelegatorsListResponse200DataDelegatorsItem] | Unset = UNSET
        if _delegators is not UNSET:
            delegators = []
            for delegators_item_data in _delegators:
                delegators_item = GetPoolsPoolIdDelegatorsListResponse200DataDelegatorsItem.from_dict(
                    delegators_item_data
                )

                delegators.append(delegators_item)

        get_pools_pool_id_delegators_list_response_200_data = cls(
            pool_id=pool_id,
            delegators=delegators,
        )

        get_pools_pool_id_delegators_list_response_200_data.additional_properties = d
        return get_pools_pool_id_delegators_list_response_200_data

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
