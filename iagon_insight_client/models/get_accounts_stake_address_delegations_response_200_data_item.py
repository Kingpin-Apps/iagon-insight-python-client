from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetAccountsStakeAddressDelegationsResponse200DataItem")


@_attrs_define
class GetAccountsStakeAddressDelegationsResponse200DataItem:
    """
    Attributes:
        active_epoch (int | Unset):
        pool_id (str | Unset):
        tx_hash (str | Unset):
        cert_index (int | Unset):
    """

    active_epoch: int | Unset = UNSET
    pool_id: str | Unset = UNSET
    tx_hash: str | Unset = UNSET
    cert_index: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active_epoch = self.active_epoch

        pool_id = self.pool_id

        tx_hash = self.tx_hash

        cert_index = self.cert_index

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active_epoch is not UNSET:
            field_dict["active_epoch"] = active_epoch
        if pool_id is not UNSET:
            field_dict["pool_id"] = pool_id
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if cert_index is not UNSET:
            field_dict["cert_index"] = cert_index

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active_epoch = d.pop("active_epoch", UNSET)

        pool_id = d.pop("pool_id", UNSET)

        tx_hash = d.pop("tx_hash", UNSET)

        cert_index = d.pop("cert_index", UNSET)

        get_accounts_stake_address_delegations_response_200_data_item = cls(
            active_epoch=active_epoch,
            pool_id=pool_id,
            tx_hash=tx_hash,
            cert_index=cert_index,
        )

        get_accounts_stake_address_delegations_response_200_data_item.additional_properties = d
        return get_accounts_stake_address_delegations_response_200_data_item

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
