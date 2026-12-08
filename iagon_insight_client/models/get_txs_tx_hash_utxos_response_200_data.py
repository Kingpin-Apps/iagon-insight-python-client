from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_txs_tx_hash_utxos_response_200_data_inputs_item import GetTxsTxHashUtxosResponse200DataInputsItem
    from ..models.get_txs_tx_hash_utxos_response_200_data_outputs_item import (
        GetTxsTxHashUtxosResponse200DataOutputsItem,
    )


T = TypeVar("T", bound="GetTxsTxHashUtxosResponse200Data")


@_attrs_define
class GetTxsTxHashUtxosResponse200Data:
    """
    Attributes:
        hash_ (str | Unset):
        inputs (list[GetTxsTxHashUtxosResponse200DataInputsItem] | Unset):
        outputs (list[GetTxsTxHashUtxosResponse200DataOutputsItem] | Unset):
    """

    hash_: str | Unset = UNSET
    inputs: list[GetTxsTxHashUtxosResponse200DataInputsItem] | Unset = UNSET
    outputs: list[GetTxsTxHashUtxosResponse200DataOutputsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_ = self.hash_

        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = inputs_item_data.to_dict()
                inputs.append(inputs_item)

        outputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.outputs, Unset):
            outputs = []
            for outputs_item_data in self.outputs:
                outputs_item = outputs_item_data.to_dict()
                outputs.append(outputs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if outputs is not UNSET:
            field_dict["outputs"] = outputs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_txs_tx_hash_utxos_response_200_data_inputs_item import (
            GetTxsTxHashUtxosResponse200DataInputsItem,
        )
        from ..models.get_txs_tx_hash_utxos_response_200_data_outputs_item import (
            GetTxsTxHashUtxosResponse200DataOutputsItem,
        )

        d = dict(src_dict)
        hash_ = d.pop("hash", UNSET)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[GetTxsTxHashUtxosResponse200DataInputsItem] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = GetTxsTxHashUtxosResponse200DataInputsItem.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        _outputs = d.pop("outputs", UNSET)
        outputs: list[GetTxsTxHashUtxosResponse200DataOutputsItem] | Unset = UNSET
        if _outputs is not UNSET:
            outputs = []
            for outputs_item_data in _outputs:
                outputs_item = GetTxsTxHashUtxosResponse200DataOutputsItem.from_dict(outputs_item_data)

                outputs.append(outputs_item)

        get_txs_tx_hash_utxos_response_200_data = cls(
            hash_=hash_,
            inputs=inputs,
            outputs=outputs,
        )

        get_txs_tx_hash_utxos_response_200_data.additional_properties = d
        return get_txs_tx_hash_utxos_response_200_data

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
