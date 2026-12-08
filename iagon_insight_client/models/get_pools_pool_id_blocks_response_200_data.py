from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetPoolsPoolIdBlocksResponse200Data")


@_attrs_define
class GetPoolsPoolIdBlocksResponse200Data:
    """
    Attributes:
        pool_id (str | Unset):
        blocks_minted (int | Unset):
        blocks_epoch (int | Unset):
        current_epoch (int | Unset):
    """

    pool_id: str | Unset = UNSET
    blocks_minted: int | Unset = UNSET
    blocks_epoch: int | Unset = UNSET
    current_epoch: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id = self.pool_id

        blocks_minted = self.blocks_minted

        blocks_epoch = self.blocks_epoch

        current_epoch = self.current_epoch

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pool_id is not UNSET:
            field_dict["pool_id"] = pool_id
        if blocks_minted is not UNSET:
            field_dict["blocks_minted"] = blocks_minted
        if blocks_epoch is not UNSET:
            field_dict["blocks_epoch"] = blocks_epoch
        if current_epoch is not UNSET:
            field_dict["current_epoch"] = current_epoch

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pool_id = d.pop("pool_id", UNSET)

        blocks_minted = d.pop("blocks_minted", UNSET)

        blocks_epoch = d.pop("blocks_epoch", UNSET)

        current_epoch = d.pop("current_epoch", UNSET)

        get_pools_pool_id_blocks_response_200_data = cls(
            pool_id=pool_id,
            blocks_minted=blocks_minted,
            blocks_epoch=blocks_epoch,
            current_epoch=current_epoch,
        )

        get_pools_pool_id_blocks_response_200_data.additional_properties = d
        return get_pools_pool_id_blocks_response_200_data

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
