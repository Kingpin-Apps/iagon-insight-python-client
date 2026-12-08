from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_scripts_script_hash_refs_response_200_data_item import GetScriptsScriptHashRefsResponse200DataItem
    from ..models.get_scripts_script_hash_refs_response_200_last_updated import (
        GetScriptsScriptHashRefsResponse200LastUpdated,
    )
    from ..models.get_scripts_script_hash_refs_response_200_pagination import (
        GetScriptsScriptHashRefsResponse200Pagination,
    )
    from ..models.get_scripts_script_hash_refs_response_200_script import GetScriptsScriptHashRefsResponse200Script


T = TypeVar("T", bound="GetScriptsScriptHashRefsResponse200")


@_attrs_define
class GetScriptsScriptHashRefsResponse200:
    """
    Attributes:
        success (bool | Unset):
        data (list[GetScriptsScriptHashRefsResponse200DataItem] | Unset):
        script (GetScriptsScriptHashRefsResponse200Script | Unset):
        pagination (GetScriptsScriptHashRefsResponse200Pagination | Unset):
        last_updated (GetScriptsScriptHashRefsResponse200LastUpdated | Unset):
    """

    success: bool | Unset = UNSET
    data: list[GetScriptsScriptHashRefsResponse200DataItem] | Unset = UNSET
    script: GetScriptsScriptHashRefsResponse200Script | Unset = UNSET
    pagination: GetScriptsScriptHashRefsResponse200Pagination | Unset = UNSET
    last_updated: GetScriptsScriptHashRefsResponse200LastUpdated | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data, Unset):
            data = []
            for data_item_data in self.data:
                data_item = data_item_data.to_dict()
                data.append(data_item)

        script: dict[str, Any] | Unset = UNSET
        if not isinstance(self.script, Unset):
            script = self.script.to_dict()

        pagination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()

        last_updated: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_updated, Unset):
            last_updated = self.last_updated.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if success is not UNSET:
            field_dict["success"] = success
        if data is not UNSET:
            field_dict["data"] = data
        if script is not UNSET:
            field_dict["script"] = script
        if pagination is not UNSET:
            field_dict["pagination"] = pagination
        if last_updated is not UNSET:
            field_dict["last_updated"] = last_updated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_scripts_script_hash_refs_response_200_data_item import (
            GetScriptsScriptHashRefsResponse200DataItem,
        )
        from ..models.get_scripts_script_hash_refs_response_200_last_updated import (
            GetScriptsScriptHashRefsResponse200LastUpdated,
        )
        from ..models.get_scripts_script_hash_refs_response_200_pagination import (
            GetScriptsScriptHashRefsResponse200Pagination,
        )
        from ..models.get_scripts_script_hash_refs_response_200_script import GetScriptsScriptHashRefsResponse200Script

        d = dict(src_dict)
        success = d.pop("success", UNSET)

        _data = d.pop("data", UNSET)
        data: list[GetScriptsScriptHashRefsResponse200DataItem] | Unset = UNSET
        if _data is not UNSET:
            data = []
            for data_item_data in _data:
                data_item = GetScriptsScriptHashRefsResponse200DataItem.from_dict(data_item_data)

                data.append(data_item)

        _script = d.pop("script", UNSET)
        script: GetScriptsScriptHashRefsResponse200Script | Unset
        if isinstance(_script, Unset):
            script = UNSET
        else:
            script = GetScriptsScriptHashRefsResponse200Script.from_dict(_script)

        _pagination = d.pop("pagination", UNSET)
        pagination: GetScriptsScriptHashRefsResponse200Pagination | Unset
        if isinstance(_pagination, Unset):
            pagination = UNSET
        else:
            pagination = GetScriptsScriptHashRefsResponse200Pagination.from_dict(_pagination)

        _last_updated = d.pop("last_updated", UNSET)
        last_updated: GetScriptsScriptHashRefsResponse200LastUpdated | Unset
        if isinstance(_last_updated, Unset):
            last_updated = UNSET
        else:
            last_updated = GetScriptsScriptHashRefsResponse200LastUpdated.from_dict(_last_updated)

        get_scripts_script_hash_refs_response_200 = cls(
            success=success,
            data=data,
            script=script,
            pagination=pagination,
            last_updated=last_updated,
        )

        get_scripts_script_hash_refs_response_200.additional_properties = d
        return get_scripts_script_hash_refs_response_200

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
