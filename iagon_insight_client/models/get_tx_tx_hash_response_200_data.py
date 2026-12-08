from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_tx_tx_hash_response_200_data_inputs_item import GetTxTxHashResponse200DataInputsItem
    from ..models.get_tx_tx_hash_response_200_data_outputs_item import GetTxTxHashResponse200DataOutputsItem


T = TypeVar("T", bound="GetTxTxHashResponse200Data")


@_attrs_define
class GetTxTxHashResponse200Data:
    """
    Attributes:
        tx_hash (str | Unset):
        block_hash (str | Unset):
        slot_no (int | Unset):
        block_no (int | Unset):
        block_time (str | Unset):
        fee (int | Unset):
        size (int | Unset):
        inputs (list[GetTxTxHashResponse200DataInputsItem] | Unset):
        outputs (list[GetTxTxHashResponse200DataOutputsItem] | Unset):
    """

    tx_hash: str | Unset = UNSET
    block_hash: str | Unset = UNSET
    slot_no: int | Unset = UNSET
    block_no: int | Unset = UNSET
    block_time: str | Unset = UNSET
    fee: int | Unset = UNSET
    size: int | Unset = UNSET
    inputs: list[GetTxTxHashResponse200DataInputsItem] | Unset = UNSET
    outputs: list[GetTxTxHashResponse200DataOutputsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        block_hash = self.block_hash

        slot_no = self.slot_no

        block_no = self.block_no

        block_time = self.block_time

        fee = self.fee

        size = self.size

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
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if block_hash is not UNSET:
            field_dict["block_hash"] = block_hash
        if slot_no is not UNSET:
            field_dict["slot_no"] = slot_no
        if block_no is not UNSET:
            field_dict["block_no"] = block_no
        if block_time is not UNSET:
            field_dict["block_time"] = block_time
        if fee is not UNSET:
            field_dict["fee"] = fee
        if size is not UNSET:
            field_dict["size"] = size
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if outputs is not UNSET:
            field_dict["outputs"] = outputs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_tx_tx_hash_response_200_data_inputs_item import GetTxTxHashResponse200DataInputsItem
        from ..models.get_tx_tx_hash_response_200_data_outputs_item import GetTxTxHashResponse200DataOutputsItem

        d = dict(src_dict)
        tx_hash = d.pop("tx_hash", UNSET)

        block_hash = d.pop("block_hash", UNSET)

        slot_no = d.pop("slot_no", UNSET)

        block_no = d.pop("block_no", UNSET)

        block_time = d.pop("block_time", UNSET)

        fee = d.pop("fee", UNSET)

        size = d.pop("size", UNSET)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[GetTxTxHashResponse200DataInputsItem] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = GetTxTxHashResponse200DataInputsItem.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        _outputs = d.pop("outputs", UNSET)
        outputs: list[GetTxTxHashResponse200DataOutputsItem] | Unset = UNSET
        if _outputs is not UNSET:
            outputs = []
            for outputs_item_data in _outputs:
                outputs_item = GetTxTxHashResponse200DataOutputsItem.from_dict(outputs_item_data)

                outputs.append(outputs_item)

        get_tx_tx_hash_response_200_data = cls(
            tx_hash=tx_hash,
            block_hash=block_hash,
            slot_no=slot_no,
            block_no=block_no,
            block_time=block_time,
            fee=fee,
            size=size,
            inputs=inputs,
            outputs=outputs,
        )

        get_tx_tx_hash_response_200_data.additional_properties = d
        return get_tx_tx_hash_response_200_data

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
