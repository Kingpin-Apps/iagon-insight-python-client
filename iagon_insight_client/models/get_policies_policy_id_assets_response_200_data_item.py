from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetPoliciesPolicyIdAssetsResponse200DataItem")


@_attrs_define
class GetPoliciesPolicyIdAssetsResponse200DataItem:
    """
    Attributes:
        asset (str | Unset):
        asset_name_ascii (None | str | Unset):
        fingerprint (str | Unset):
        quantity (str | Unset):
    """

    asset: str | Unset = UNSET
    asset_name_ascii: None | str | Unset = UNSET
    fingerprint: str | Unset = UNSET
    quantity: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        asset = self.asset

        asset_name_ascii: None | str | Unset
        if isinstance(self.asset_name_ascii, Unset):
            asset_name_ascii = UNSET
        else:
            asset_name_ascii = self.asset_name_ascii

        fingerprint = self.fingerprint

        quantity = self.quantity

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if asset is not UNSET:
            field_dict["asset"] = asset
        if asset_name_ascii is not UNSET:
            field_dict["asset_name_ascii"] = asset_name_ascii
        if fingerprint is not UNSET:
            field_dict["fingerprint"] = fingerprint
        if quantity is not UNSET:
            field_dict["quantity"] = quantity

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        asset = d.pop("asset", UNSET)

        def _parse_asset_name_ascii(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        asset_name_ascii = _parse_asset_name_ascii(d.pop("asset_name_ascii", UNSET))

        fingerprint = d.pop("fingerprint", UNSET)

        quantity = d.pop("quantity", UNSET)

        get_policies_policy_id_assets_response_200_data_item = cls(
            asset=asset,
            asset_name_ascii=asset_name_ascii,
            fingerprint=fingerprint,
            quantity=quantity,
        )

        get_policies_policy_id_assets_response_200_data_item.additional_properties = d
        return get_policies_policy_id_assets_response_200_data_item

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
