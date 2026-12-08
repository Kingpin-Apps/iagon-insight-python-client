from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetBlocksHashOrNumberTxsResponse200Data")


@_attrs_define
class GetBlocksHashOrNumberTxsResponse200Data:
    """
    Attributes:
        block_hash (str | Unset):
        block_no (int | Unset):
        txs (list[str] | Unset):
    """

    block_hash: str | Unset = UNSET
    block_no: int | Unset = UNSET
    txs: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        block_hash = self.block_hash

        block_no = self.block_no

        txs: list[str] | Unset = UNSET
        if not isinstance(self.txs, Unset):
            txs = self.txs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if block_hash is not UNSET:
            field_dict["block_hash"] = block_hash
        if block_no is not UNSET:
            field_dict["block_no"] = block_no
        if txs is not UNSET:
            field_dict["txs"] = txs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        block_hash = d.pop("block_hash", UNSET)

        block_no = d.pop("block_no", UNSET)

        txs = cast(list[str], d.pop("txs", UNSET))

        get_blocks_hash_or_number_txs_response_200_data = cls(
            block_hash=block_hash,
            block_no=block_no,
            txs=txs,
        )

        get_blocks_hash_or_number_txs_response_200_data.additional_properties = d
        return get_blocks_hash_or_number_txs_response_200_data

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
