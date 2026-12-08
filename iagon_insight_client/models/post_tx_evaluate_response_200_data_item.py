from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostTxEvaluateResponse200DataItem")


@_attrs_define
class PostTxEvaluateResponse200DataItem:
    """
    Attributes:
        index (int | Unset):
        purpose (str | Unset):
        memory (int | Unset):
        cpu (int | Unset):
    """

    index: int | Unset = UNSET
    purpose: str | Unset = UNSET
    memory: int | Unset = UNSET
    cpu: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        index = self.index

        purpose = self.purpose

        memory = self.memory

        cpu = self.cpu

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if index is not UNSET:
            field_dict["index"] = index
        if purpose is not UNSET:
            field_dict["purpose"] = purpose
        if memory is not UNSET:
            field_dict["memory"] = memory
        if cpu is not UNSET:
            field_dict["cpu"] = cpu

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        index = d.pop("index", UNSET)

        purpose = d.pop("purpose", UNSET)

        memory = d.pop("memory", UNSET)

        cpu = d.pop("cpu", UNSET)

        post_tx_evaluate_response_200_data_item = cls(
            index=index,
            purpose=purpose,
            memory=memory,
            cpu=cpu,
        )

        post_tx_evaluate_response_200_data_item.additional_properties = d
        return post_tx_evaluate_response_200_data_item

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
