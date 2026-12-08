from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_assets_asset_response_200_data_metadata import GetAssetsAssetResponse200DataMetadata


T = TypeVar("T", bound="GetAssetsAssetResponse200Data")


@_attrs_define
class GetAssetsAssetResponse200Data:
    """
    Attributes:
        policy_id (str | Unset):
        asset_name (str | Unset):
        asset_name_ascii (str | Unset):
        fingerprint (str | Unset):
        total_supply (str | Unset):
        mint_count (int | Unset):
        burn_count (int | Unset):
        first_mint_tx (str | Unset):
        first_mint_slot (int | Unset):
        first_mint_time (str | Unset):
        metadata (GetAssetsAssetResponse200DataMetadata | Unset):
        metadata_source (str | Unset):
    """

    policy_id: str | Unset = UNSET
    asset_name: str | Unset = UNSET
    asset_name_ascii: str | Unset = UNSET
    fingerprint: str | Unset = UNSET
    total_supply: str | Unset = UNSET
    mint_count: int | Unset = UNSET
    burn_count: int | Unset = UNSET
    first_mint_tx: str | Unset = UNSET
    first_mint_slot: int | Unset = UNSET
    first_mint_time: str | Unset = UNSET
    metadata: GetAssetsAssetResponse200DataMetadata | Unset = UNSET
    metadata_source: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        policy_id = self.policy_id

        asset_name = self.asset_name

        asset_name_ascii = self.asset_name_ascii

        fingerprint = self.fingerprint

        total_supply = self.total_supply

        mint_count = self.mint_count

        burn_count = self.burn_count

        first_mint_tx = self.first_mint_tx

        first_mint_slot = self.first_mint_slot

        first_mint_time = self.first_mint_time

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        metadata_source = self.metadata_source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if policy_id is not UNSET:
            field_dict["policy_id"] = policy_id
        if asset_name is not UNSET:
            field_dict["asset_name"] = asset_name
        if asset_name_ascii is not UNSET:
            field_dict["asset_name_ascii"] = asset_name_ascii
        if fingerprint is not UNSET:
            field_dict["fingerprint"] = fingerprint
        if total_supply is not UNSET:
            field_dict["total_supply"] = total_supply
        if mint_count is not UNSET:
            field_dict["mint_count"] = mint_count
        if burn_count is not UNSET:
            field_dict["burn_count"] = burn_count
        if first_mint_tx is not UNSET:
            field_dict["first_mint_tx"] = first_mint_tx
        if first_mint_slot is not UNSET:
            field_dict["first_mint_slot"] = first_mint_slot
        if first_mint_time is not UNSET:
            field_dict["first_mint_time"] = first_mint_time
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if metadata_source is not UNSET:
            field_dict["metadata_source"] = metadata_source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_assets_asset_response_200_data_metadata import GetAssetsAssetResponse200DataMetadata

        d = dict(src_dict)
        policy_id = d.pop("policy_id", UNSET)

        asset_name = d.pop("asset_name", UNSET)

        asset_name_ascii = d.pop("asset_name_ascii", UNSET)

        fingerprint = d.pop("fingerprint", UNSET)

        total_supply = d.pop("total_supply", UNSET)

        mint_count = d.pop("mint_count", UNSET)

        burn_count = d.pop("burn_count", UNSET)

        first_mint_tx = d.pop("first_mint_tx", UNSET)

        first_mint_slot = d.pop("first_mint_slot", UNSET)

        first_mint_time = d.pop("first_mint_time", UNSET)

        _metadata = d.pop("metadata", UNSET)
        metadata: GetAssetsAssetResponse200DataMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = GetAssetsAssetResponse200DataMetadata.from_dict(_metadata)

        metadata_source = d.pop("metadata_source", UNSET)

        get_assets_asset_response_200_data = cls(
            policy_id=policy_id,
            asset_name=asset_name,
            asset_name_ascii=asset_name_ascii,
            fingerprint=fingerprint,
            total_supply=total_supply,
            mint_count=mint_count,
            burn_count=burn_count,
            first_mint_tx=first_mint_tx,
            first_mint_slot=first_mint_slot,
            first_mint_time=first_mint_time,
            metadata=metadata,
            metadata_source=metadata_source,
        )

        get_assets_asset_response_200_data.additional_properties = d
        return get_assets_asset_response_200_data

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
