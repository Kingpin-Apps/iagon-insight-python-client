from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetPoolsPoolIdUpdatesResponse200DataItem")


@_attrs_define
class GetPoolsPoolIdUpdatesResponse200DataItem:
    """
    Attributes:
        tx_hash (str | Unset):
        cert_index (int | Unset):
        action (str | Unset):
        epoch (int | Unset):
    """

    tx_hash: str | Unset = UNSET
    cert_index: int | Unset = UNSET
    action: str | Unset = UNSET
    epoch: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        cert_index = self.cert_index

        action = self.action

        epoch = self.epoch

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if cert_index is not UNSET:
            field_dict["cert_index"] = cert_index
        if action is not UNSET:
            field_dict["action"] = action
        if epoch is not UNSET:
            field_dict["epoch"] = epoch

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("tx_hash", UNSET)

        cert_index = d.pop("cert_index", UNSET)

        action = d.pop("action", UNSET)

        epoch = d.pop("epoch", UNSET)

        get_pools_pool_id_updates_response_200_data_item = cls(
            tx_hash=tx_hash,
            cert_index=cert_index,
            action=action,
            epoch=epoch,
        )

        get_pools_pool_id_updates_response_200_data_item.additional_properties = d
        return get_pools_pool_id_updates_response_200_data_item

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
