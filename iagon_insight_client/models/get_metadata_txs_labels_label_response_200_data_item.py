from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetMetadataTxsLabelsLabelResponse200DataItem")


@_attrs_define
class GetMetadataTxsLabelsLabelResponse200DataItem:
    """
    Attributes:
        tx_hash (str | Unset):
        json_metadata (list[str] | Unset):
    """

    tx_hash: str | Unset = UNSET
    json_metadata: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        json_metadata: list[str] | Unset = UNSET
        if not isinstance(self.json_metadata, Unset):
            json_metadata = self.json_metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if json_metadata is not UNSET:
            field_dict["json_metadata"] = json_metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("tx_hash", UNSET)

        json_metadata = cast(list[str], d.pop("json_metadata", UNSET))

        get_metadata_txs_labels_label_response_200_data_item = cls(
            tx_hash=tx_hash,
            json_metadata=json_metadata,
        )

        get_metadata_txs_labels_label_response_200_data_item.additional_properties = d
        return get_metadata_txs_labels_label_response_200_data_item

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
