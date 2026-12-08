from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_tx_address_address_response_200_data_item_outputs_item_value_assets import (
        GetTxAddressAddressResponse200DataItemOutputsItemValueAssets,
    )


T = TypeVar("T", bound="GetTxAddressAddressResponse200DataItemOutputsItemValue")


@_attrs_define
class GetTxAddressAddressResponse200DataItemOutputsItemValue:
    """
    Attributes:
        lovelace (int | Unset): An unsigned ledger amount (0...2^64-1). Decoded as Swift.UInt64.
        assets (GetTxAddressAddressResponse200DataItemOutputsItemValueAssets | Unset):
    """

    lovelace: int | Unset = UNSET
    assets: GetTxAddressAddressResponse200DataItemOutputsItemValueAssets | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lovelace = self.lovelace

        assets: dict[str, Any] | Unset = UNSET
        if not isinstance(self.assets, Unset):
            assets = self.assets.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if lovelace is not UNSET:
            field_dict["lovelace"] = lovelace
        if assets is not UNSET:
            field_dict["assets"] = assets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_tx_address_address_response_200_data_item_outputs_item_value_assets import (
            GetTxAddressAddressResponse200DataItemOutputsItemValueAssets,
        )

        d = dict(src_dict)
        lovelace = d.pop("lovelace", UNSET)

        _assets = d.pop("assets", UNSET)
        assets: GetTxAddressAddressResponse200DataItemOutputsItemValueAssets | Unset
        if isinstance(_assets, Unset):
            assets = UNSET
        else:
            assets = GetTxAddressAddressResponse200DataItemOutputsItemValueAssets.from_dict(_assets)

        get_tx_address_address_response_200_data_item_outputs_item_value = cls(
            lovelace=lovelace,
            assets=assets,
        )

        get_tx_address_address_response_200_data_item_outputs_item_value.additional_properties = d
        return get_tx_address_address_response_200_data_item_outputs_item_value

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
