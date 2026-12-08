from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetBlocksLatestResponse200Data")


@_attrs_define
class GetBlocksLatestResponse200Data:
    """
    Attributes:
        hash_ (str | Unset):
        block_no (int | Unset):
        slot_no (int | Unset):
        epoch_no (int | Unset):
        epoch_slot (int | Unset):
        time (str | Unset):
        size (int | Unset):
        tx_count (int | Unset):
        fees (str | Unset):
        proto_major (int | Unset):
        proto_minor (int | Unset):
        slot_leader (str | Unset):
        previous_block (str | Unset):
        next_block (None | str | Unset):
        confirmations (int | Unset):
    """

    hash_: str | Unset = UNSET
    block_no: int | Unset = UNSET
    slot_no: int | Unset = UNSET
    epoch_no: int | Unset = UNSET
    epoch_slot: int | Unset = UNSET
    time: str | Unset = UNSET
    size: int | Unset = UNSET
    tx_count: int | Unset = UNSET
    fees: str | Unset = UNSET
    proto_major: int | Unset = UNSET
    proto_minor: int | Unset = UNSET
    slot_leader: str | Unset = UNSET
    previous_block: str | Unset = UNSET
    next_block: None | str | Unset = UNSET
    confirmations: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hash_ = self.hash_

        block_no = self.block_no

        slot_no = self.slot_no

        epoch_no = self.epoch_no

        epoch_slot = self.epoch_slot

        time = self.time

        size = self.size

        tx_count = self.tx_count

        fees = self.fees

        proto_major = self.proto_major

        proto_minor = self.proto_minor

        slot_leader = self.slot_leader

        previous_block = self.previous_block

        next_block: None | str | Unset
        if isinstance(self.next_block, Unset):
            next_block = UNSET
        else:
            next_block = self.next_block

        confirmations = self.confirmations

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if block_no is not UNSET:
            field_dict["block_no"] = block_no
        if slot_no is not UNSET:
            field_dict["slot_no"] = slot_no
        if epoch_no is not UNSET:
            field_dict["epoch_no"] = epoch_no
        if epoch_slot is not UNSET:
            field_dict["epoch_slot"] = epoch_slot
        if time is not UNSET:
            field_dict["time"] = time
        if size is not UNSET:
            field_dict["size"] = size
        if tx_count is not UNSET:
            field_dict["tx_count"] = tx_count
        if fees is not UNSET:
            field_dict["fees"] = fees
        if proto_major is not UNSET:
            field_dict["proto_major"] = proto_major
        if proto_minor is not UNSET:
            field_dict["proto_minor"] = proto_minor
        if slot_leader is not UNSET:
            field_dict["slot_leader"] = slot_leader
        if previous_block is not UNSET:
            field_dict["previous_block"] = previous_block
        if next_block is not UNSET:
            field_dict["next_block"] = next_block
        if confirmations is not UNSET:
            field_dict["confirmations"] = confirmations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hash_ = d.pop("hash", UNSET)

        block_no = d.pop("block_no", UNSET)

        slot_no = d.pop("slot_no", UNSET)

        epoch_no = d.pop("epoch_no", UNSET)

        epoch_slot = d.pop("epoch_slot", UNSET)

        time = d.pop("time", UNSET)

        size = d.pop("size", UNSET)

        tx_count = d.pop("tx_count", UNSET)

        fees = d.pop("fees", UNSET)

        proto_major = d.pop("proto_major", UNSET)

        proto_minor = d.pop("proto_minor", UNSET)

        slot_leader = d.pop("slot_leader", UNSET)

        previous_block = d.pop("previous_block", UNSET)

        def _parse_next_block(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_block = _parse_next_block(d.pop("next_block", UNSET))

        confirmations = d.pop("confirmations", UNSET)

        get_blocks_latest_response_200_data = cls(
            hash_=hash_,
            block_no=block_no,
            slot_no=slot_no,
            epoch_no=epoch_no,
            epoch_slot=epoch_slot,
            time=time,
            size=size,
            tx_count=tx_count,
            fees=fees,
            proto_major=proto_major,
            proto_minor=proto_minor,
            slot_leader=slot_leader,
            previous_block=previous_block,
            next_block=next_block,
            confirmations=confirmations,
        )

        get_blocks_latest_response_200_data.additional_properties = d
        return get_blocks_latest_response_200_data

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
