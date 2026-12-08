from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PostTxEvaluateBody")


@_attrs_define
class PostTxEvaluateBody:
    """
    Attributes:
        tx (str): Transaction as CBOR hex, signed for submit
        additional_utxos (list[Any] | Unset): Outputs the transaction spends that are not on chain yet, in MeshJS UTxO
            shape, up to 200
        additional_txs (list[Any] | Unset): Unconfirmed transactions as CBOR hex whose outputs it spends, up to 10
    """

    tx: str
    additional_utxos: list[Any] | Unset = UNSET
    additional_txs: list[Any] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx = self.tx

        additional_utxos: list[Any] | Unset = UNSET
        if not isinstance(self.additional_utxos, Unset):
            additional_utxos = self.additional_utxos

        additional_txs: list[Any] | Unset = UNSET
        if not isinstance(self.additional_txs, Unset):
            additional_txs = self.additional_txs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tx": tx,
            }
        )
        if additional_utxos is not UNSET:
            field_dict["additionalUtxos"] = additional_utxos
        if additional_txs is not UNSET:
            field_dict["additionalTxs"] = additional_txs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx = d.pop("tx")

        additional_utxos = cast(list[Any], d.pop("additionalUtxos", UNSET))

        additional_txs = cast(list[Any], d.pop("additionalTxs", UNSET))

        post_tx_evaluate_body = cls(
            tx=tx,
            additional_utxos=additional_utxos,
            additional_txs=additional_txs,
        )

        post_tx_evaluate_body.additional_properties = d
        return post_tx_evaluate_body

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
