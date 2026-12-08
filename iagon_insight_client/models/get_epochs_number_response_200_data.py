from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetEpochsNumberResponse200Data")


@_attrs_define
class GetEpochsNumberResponse200Data:
    """
    Attributes:
        epoch (int | Unset):
        start_time (str | Unset):
        end_time (str | Unset):
        first_block_time (str | Unset):
        last_block_time (str | Unset):
        block_count (int | Unset):
        tx_count (int | Unset):
        output (str | Unset):
        fees (str | Unset):
        active_stake (str | Unset):
    """

    epoch: int | Unset = UNSET
    start_time: str | Unset = UNSET
    end_time: str | Unset = UNSET
    first_block_time: str | Unset = UNSET
    last_block_time: str | Unset = UNSET
    block_count: int | Unset = UNSET
    tx_count: int | Unset = UNSET
    output: str | Unset = UNSET
    fees: str | Unset = UNSET
    active_stake: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch = self.epoch

        start_time = self.start_time

        end_time = self.end_time

        first_block_time = self.first_block_time

        last_block_time = self.last_block_time

        block_count = self.block_count

        tx_count = self.tx_count

        output = self.output

        fees = self.fees

        active_stake = self.active_stake

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if start_time is not UNSET:
            field_dict["start_time"] = start_time
        if end_time is not UNSET:
            field_dict["end_time"] = end_time
        if first_block_time is not UNSET:
            field_dict["first_block_time"] = first_block_time
        if last_block_time is not UNSET:
            field_dict["last_block_time"] = last_block_time
        if block_count is not UNSET:
            field_dict["block_count"] = block_count
        if tx_count is not UNSET:
            field_dict["tx_count"] = tx_count
        if output is not UNSET:
            field_dict["output"] = output
        if fees is not UNSET:
            field_dict["fees"] = fees
        if active_stake is not UNSET:
            field_dict["active_stake"] = active_stake

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        epoch = d.pop("epoch", UNSET)

        start_time = d.pop("start_time", UNSET)

        end_time = d.pop("end_time", UNSET)

        first_block_time = d.pop("first_block_time", UNSET)

        last_block_time = d.pop("last_block_time", UNSET)

        block_count = d.pop("block_count", UNSET)

        tx_count = d.pop("tx_count", UNSET)

        output = d.pop("output", UNSET)

        fees = d.pop("fees", UNSET)

        active_stake = d.pop("active_stake", UNSET)

        get_epochs_number_response_200_data = cls(
            epoch=epoch,
            start_time=start_time,
            end_time=end_time,
            first_block_time=first_block_time,
            last_block_time=last_block_time,
            block_count=block_count,
            tx_count=tx_count,
            output=output,
            fees=fees,
            active_stake=active_stake,
        )

        get_epochs_number_response_200_data.additional_properties = d
        return get_epochs_number_response_200_data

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
