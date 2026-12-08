from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetTxsTxHashMetadataResponse200DataItem")


@_attrs_define
class GetTxsTxHashMetadataResponse200DataItem:
    """
    Attributes:
        label (str | Unset):
        json_metadata (Any | Unset): Free-form JSON from the ledger (datum, redeemer, metadata, native script). Decoded
            as LedgerJSON, with numbers kept exact.
        cbor_metadata (str | Unset):
    """

    label: str | Unset = UNSET
    json_metadata: Any | Unset = UNSET
    cbor_metadata: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        json_metadata = self.json_metadata

        cbor_metadata = self.cbor_metadata

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if label is not UNSET:
            field_dict["label"] = label
        if json_metadata is not UNSET:
            field_dict["json_metadata"] = json_metadata
        if cbor_metadata is not UNSET:
            field_dict["cbor_metadata"] = cbor_metadata

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        label = d.pop("label", UNSET)

        json_metadata = d.pop("json_metadata", UNSET)

        cbor_metadata = d.pop("cbor_metadata", UNSET)

        get_txs_tx_hash_metadata_response_200_data_item = cls(
            label=label,
            json_metadata=json_metadata,
            cbor_metadata=cbor_metadata,
        )

        get_txs_tx_hash_metadata_response_200_data_item.additional_properties = d
        return get_txs_tx_hash_metadata_response_200_data_item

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
