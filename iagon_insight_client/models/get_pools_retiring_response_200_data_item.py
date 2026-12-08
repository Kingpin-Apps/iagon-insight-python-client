from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetPoolsRetiringResponse200DataItem")


@_attrs_define
class GetPoolsRetiringResponse200DataItem:
    """
    Attributes:
        pool_id (str | Unset):
        retiring_epoch (int | Unset):
        announced_tx_hash (str | Unset):
    """

    pool_id: str | Unset = UNSET
    retiring_epoch: int | Unset = UNSET
    announced_tx_hash: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id = self.pool_id

        retiring_epoch = self.retiring_epoch

        announced_tx_hash = self.announced_tx_hash

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pool_id is not UNSET:
            field_dict["pool_id"] = pool_id
        if retiring_epoch is not UNSET:
            field_dict["retiring_epoch"] = retiring_epoch
        if announced_tx_hash is not UNSET:
            field_dict["announced_tx_hash"] = announced_tx_hash

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pool_id = d.pop("pool_id", UNSET)

        retiring_epoch = d.pop("retiring_epoch", UNSET)

        announced_tx_hash = d.pop("announced_tx_hash", UNSET)

        get_pools_retiring_response_200_data_item = cls(
            pool_id=pool_id,
            retiring_epoch=retiring_epoch,
            announced_tx_hash=announced_tx_hash,
        )

        get_pools_retiring_response_200_data_item.additional_properties = d
        return get_pools_retiring_response_200_data_item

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
