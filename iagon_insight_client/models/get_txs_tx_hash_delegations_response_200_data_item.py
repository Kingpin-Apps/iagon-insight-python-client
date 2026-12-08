from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetTxsTxHashDelegationsResponse200DataItem")


@_attrs_define
class GetTxsTxHashDelegationsResponse200DataItem:
    """
    Attributes:
        cert_index (int | Unset):
        stake_address (str | Unset):
        pool_id (str | Unset):
        active_epoch_no (int | Unset):
    """

    cert_index: int | Unset = UNSET
    stake_address: str | Unset = UNSET
    pool_id: str | Unset = UNSET
    active_epoch_no: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cert_index = self.cert_index

        stake_address = self.stake_address

        pool_id = self.pool_id

        active_epoch_no = self.active_epoch_no

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cert_index is not UNSET:
            field_dict["cert_index"] = cert_index
        if stake_address is not UNSET:
            field_dict["stake_address"] = stake_address
        if pool_id is not UNSET:
            field_dict["pool_id"] = pool_id
        if active_epoch_no is not UNSET:
            field_dict["active_epoch_no"] = active_epoch_no

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cert_index = d.pop("cert_index", UNSET)

        stake_address = d.pop("stake_address", UNSET)

        pool_id = d.pop("pool_id", UNSET)

        active_epoch_no = d.pop("active_epoch_no", UNSET)

        get_txs_tx_hash_delegations_response_200_data_item = cls(
            cert_index=cert_index,
            stake_address=stake_address,
            pool_id=pool_id,
            active_epoch_no=active_epoch_no,
        )

        get_txs_tx_hash_delegations_response_200_data_item.additional_properties = d
        return get_txs_tx_hash_delegations_response_200_data_item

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
