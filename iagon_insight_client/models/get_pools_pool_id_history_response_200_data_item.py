from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetPoolsPoolIdHistoryResponse200DataItem")


@_attrs_define
class GetPoolsPoolIdHistoryResponse200DataItem:
    """
    Attributes:
        epoch (int | Unset):
        active_stake (str | Unset):
        delegators (int | Unset):
        blocks (int | Unset):
    """

    epoch: int | Unset = UNSET
    active_stake: str | Unset = UNSET
    delegators: int | Unset = UNSET
    blocks: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch = self.epoch

        active_stake = self.active_stake

        delegators = self.delegators

        blocks = self.blocks

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if active_stake is not UNSET:
            field_dict["active_stake"] = active_stake
        if delegators is not UNSET:
            field_dict["delegators"] = delegators
        if blocks is not UNSET:
            field_dict["blocks"] = blocks

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        epoch = d.pop("epoch", UNSET)

        active_stake = d.pop("active_stake", UNSET)

        delegators = d.pop("delegators", UNSET)

        blocks = d.pop("blocks", UNSET)

        get_pools_pool_id_history_response_200_data_item = cls(
            epoch=epoch,
            active_stake=active_stake,
            delegators=delegators,
            blocks=blocks,
        )

        get_pools_pool_id_history_response_200_data_item.additional_properties = d
        return get_pools_pool_id_history_response_200_data_item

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
