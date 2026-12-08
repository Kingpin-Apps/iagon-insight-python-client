from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetDatumDatumHashResponse200Data")


@_attrs_define
class GetDatumDatumHashResponse200Data:
    """
    Attributes:
        datum_hash (str | Unset):
        creation_tx (str | Unset):
        value (Any | Unset): Free-form JSON from the ledger (datum, redeemer, metadata, native script). Decoded as
            LedgerJSON, with numbers kept exact.
    """

    datum_hash: str | Unset = UNSET
    creation_tx: str | Unset = UNSET
    value: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        datum_hash = self.datum_hash

        creation_tx = self.creation_tx

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if datum_hash is not UNSET:
            field_dict["datum_hash"] = datum_hash
        if creation_tx is not UNSET:
            field_dict["creation_tx"] = creation_tx
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        datum_hash = d.pop("datum_hash", UNSET)

        creation_tx = d.pop("creation_tx", UNSET)

        value = d.pop("value", UNSET)

        get_datum_datum_hash_response_200_data = cls(
            datum_hash=datum_hash,
            creation_tx=creation_tx,
            value=value,
        )

        get_datum_datum_hash_response_200_data.additional_properties = d
        return get_datum_datum_hash_response_200_data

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
