from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_pools_pool_id_response_200_data_relays_item import GetPoolsPoolIdResponse200DataRelaysItem


T = TypeVar("T", bound="GetPoolsPoolIdResponse200Data")


@_attrs_define
class GetPoolsPoolIdResponse200Data:
    """
    Attributes:
        pool_id (str | Unset):
        pool_id_hex (str | Unset):
        vrf_key_hash (str | Unset):
        pledge (str | Unset):
        margin (float | Unset):
        fixed_cost (str | Unset):
        reward_account (str | Unset):
        owners (list[str] | Unset):
        relays (list[GetPoolsPoolIdResponse200DataRelaysItem] | Unset):
        metadata_url (str | Unset):
        metadata_hash (str | Unset):
        active_stake (str | Unset):
        live_stake (str | Unset):
        delegator_count (int | Unset):
        blocks_minted (int | Unset):
        blocks_epoch (int | Unset):
        saturation (float | Unset):
        status (str | Unset):
        retiring_epoch (int | None | Unset):
    """

    pool_id: str | Unset = UNSET
    pool_id_hex: str | Unset = UNSET
    vrf_key_hash: str | Unset = UNSET
    pledge: str | Unset = UNSET
    margin: float | Unset = UNSET
    fixed_cost: str | Unset = UNSET
    reward_account: str | Unset = UNSET
    owners: list[str] | Unset = UNSET
    relays: list[GetPoolsPoolIdResponse200DataRelaysItem] | Unset = UNSET
    metadata_url: str | Unset = UNSET
    metadata_hash: str | Unset = UNSET
    active_stake: str | Unset = UNSET
    live_stake: str | Unset = UNSET
    delegator_count: int | Unset = UNSET
    blocks_minted: int | Unset = UNSET
    blocks_epoch: int | Unset = UNSET
    saturation: float | Unset = UNSET
    status: str | Unset = UNSET
    retiring_epoch: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pool_id = self.pool_id

        pool_id_hex = self.pool_id_hex

        vrf_key_hash = self.vrf_key_hash

        pledge = self.pledge

        margin = self.margin

        fixed_cost = self.fixed_cost

        reward_account = self.reward_account

        owners: list[str] | Unset = UNSET
        if not isinstance(self.owners, Unset):
            owners = self.owners

        relays: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.relays, Unset):
            relays = []
            for relays_item_data in self.relays:
                relays_item = relays_item_data.to_dict()
                relays.append(relays_item)

        metadata_url = self.metadata_url

        metadata_hash = self.metadata_hash

        active_stake = self.active_stake

        live_stake = self.live_stake

        delegator_count = self.delegator_count

        blocks_minted = self.blocks_minted

        blocks_epoch = self.blocks_epoch

        saturation = self.saturation

        status = self.status

        retiring_epoch: int | None | Unset
        if isinstance(self.retiring_epoch, Unset):
            retiring_epoch = UNSET
        else:
            retiring_epoch = self.retiring_epoch

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if pool_id is not UNSET:
            field_dict["pool_id"] = pool_id
        if pool_id_hex is not UNSET:
            field_dict["pool_id_hex"] = pool_id_hex
        if vrf_key_hash is not UNSET:
            field_dict["vrf_key_hash"] = vrf_key_hash
        if pledge is not UNSET:
            field_dict["pledge"] = pledge
        if margin is not UNSET:
            field_dict["margin"] = margin
        if fixed_cost is not UNSET:
            field_dict["fixed_cost"] = fixed_cost
        if reward_account is not UNSET:
            field_dict["reward_account"] = reward_account
        if owners is not UNSET:
            field_dict["owners"] = owners
        if relays is not UNSET:
            field_dict["relays"] = relays
        if metadata_url is not UNSET:
            field_dict["metadata_url"] = metadata_url
        if metadata_hash is not UNSET:
            field_dict["metadata_hash"] = metadata_hash
        if active_stake is not UNSET:
            field_dict["active_stake"] = active_stake
        if live_stake is not UNSET:
            field_dict["live_stake"] = live_stake
        if delegator_count is not UNSET:
            field_dict["delegator_count"] = delegator_count
        if blocks_minted is not UNSET:
            field_dict["blocks_minted"] = blocks_minted
        if blocks_epoch is not UNSET:
            field_dict["blocks_epoch"] = blocks_epoch
        if saturation is not UNSET:
            field_dict["saturation"] = saturation
        if status is not UNSET:
            field_dict["status"] = status
        if retiring_epoch is not UNSET:
            field_dict["retiring_epoch"] = retiring_epoch

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_pools_pool_id_response_200_data_relays_item import GetPoolsPoolIdResponse200DataRelaysItem

        d = dict(src_dict)
        pool_id = d.pop("pool_id", UNSET)

        pool_id_hex = d.pop("pool_id_hex", UNSET)

        vrf_key_hash = d.pop("vrf_key_hash", UNSET)

        pledge = d.pop("pledge", UNSET)

        margin = d.pop("margin", UNSET)

        fixed_cost = d.pop("fixed_cost", UNSET)

        reward_account = d.pop("reward_account", UNSET)

        owners = cast(list[str], d.pop("owners", UNSET))

        _relays = d.pop("relays", UNSET)
        relays: list[GetPoolsPoolIdResponse200DataRelaysItem] | Unset = UNSET
        if _relays is not UNSET:
            relays = []
            for relays_item_data in _relays:
                relays_item = GetPoolsPoolIdResponse200DataRelaysItem.from_dict(relays_item_data)

                relays.append(relays_item)

        metadata_url = d.pop("metadata_url", UNSET)

        metadata_hash = d.pop("metadata_hash", UNSET)

        active_stake = d.pop("active_stake", UNSET)

        live_stake = d.pop("live_stake", UNSET)

        delegator_count = d.pop("delegator_count", UNSET)

        blocks_minted = d.pop("blocks_minted", UNSET)

        blocks_epoch = d.pop("blocks_epoch", UNSET)

        saturation = d.pop("saturation", UNSET)

        status = d.pop("status", UNSET)

        def _parse_retiring_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        retiring_epoch = _parse_retiring_epoch(d.pop("retiring_epoch", UNSET))

        get_pools_pool_id_response_200_data = cls(
            pool_id=pool_id,
            pool_id_hex=pool_id_hex,
            vrf_key_hash=vrf_key_hash,
            pledge=pledge,
            margin=margin,
            fixed_cost=fixed_cost,
            reward_account=reward_account,
            owners=owners,
            relays=relays,
            metadata_url=metadata_url,
            metadata_hash=metadata_hash,
            active_stake=active_stake,
            live_stake=live_stake,
            delegator_count=delegator_count,
            blocks_minted=blocks_minted,
            blocks_epoch=blocks_epoch,
            saturation=saturation,
            status=status,
            retiring_epoch=retiring_epoch,
        )

        get_pools_pool_id_response_200_data.additional_properties = d
        return get_pools_pool_id_response_200_data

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
