from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetScriptsScriptHashRedeemersResponse200Pagination")


@_attrs_define
class GetScriptsScriptHashRedeemersResponse200Pagination:
    """
    Attributes:
        limit (int | Unset):
        offset (int | Unset):
        total (int | Unset):
        has_more (bool | Unset):
        total_capped (bool | Unset):
    """

    limit: int | Unset = UNSET
    offset: int | Unset = UNSET
    total: int | Unset = UNSET
    has_more: bool | Unset = UNSET
    total_capped: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        limit = self.limit

        offset = self.offset

        total = self.total

        has_more = self.has_more

        total_capped = self.total_capped

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if limit is not UNSET:
            field_dict["limit"] = limit
        if offset is not UNSET:
            field_dict["offset"] = offset
        if total is not UNSET:
            field_dict["total"] = total
        if has_more is not UNSET:
            field_dict["hasMore"] = has_more
        if total_capped is not UNSET:
            field_dict["totalCapped"] = total_capped

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        limit = d.pop("limit", UNSET)

        offset = d.pop("offset", UNSET)

        total = d.pop("total", UNSET)

        has_more = d.pop("hasMore", UNSET)

        total_capped = d.pop("totalCapped", UNSET)

        get_scripts_script_hash_redeemers_response_200_pagination = cls(
            limit=limit,
            offset=offset,
            total=total,
            has_more=has_more,
            total_capped=total_capped,
        )

        get_scripts_script_hash_redeemers_response_200_pagination.additional_properties = d
        return get_scripts_script_hash_redeemers_response_200_pagination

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
