from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetGovernanceProposalsResponse200DataItem")


@_attrs_define
class GetGovernanceProposalsResponse200DataItem:
    """
    Attributes:
        tx_hash (str | Unset):
        cert_index (int | Unset):
        proposal_id (str | Unset):
        type_ (str | Unset):
        deposit (str | Unset):
        return_address (str | Unset):
        expiration_epoch (int | Unset):
        anchor_url (str | Unset):
        anchor_hash (str | Unset):
        status (str | Unset):
        ratified_epoch (int | None | Unset):
        enacted_epoch (int | None | Unset):
        dropped_epoch (int | None | Unset):
        expired_epoch (int | None | Unset):
    """

    tx_hash: str | Unset = UNSET
    cert_index: int | Unset = UNSET
    proposal_id: str | Unset = UNSET
    type_: str | Unset = UNSET
    deposit: str | Unset = UNSET
    return_address: str | Unset = UNSET
    expiration_epoch: int | Unset = UNSET
    anchor_url: str | Unset = UNSET
    anchor_hash: str | Unset = UNSET
    status: str | Unset = UNSET
    ratified_epoch: int | None | Unset = UNSET
    enacted_epoch: int | None | Unset = UNSET
    dropped_epoch: int | None | Unset = UNSET
    expired_epoch: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        cert_index = self.cert_index

        proposal_id = self.proposal_id

        type_ = self.type_

        deposit = self.deposit

        return_address = self.return_address

        expiration_epoch = self.expiration_epoch

        anchor_url = self.anchor_url

        anchor_hash = self.anchor_hash

        status = self.status

        ratified_epoch: int | None | Unset
        if isinstance(self.ratified_epoch, Unset):
            ratified_epoch = UNSET
        else:
            ratified_epoch = self.ratified_epoch

        enacted_epoch: int | None | Unset
        if isinstance(self.enacted_epoch, Unset):
            enacted_epoch = UNSET
        else:
            enacted_epoch = self.enacted_epoch

        dropped_epoch: int | None | Unset
        if isinstance(self.dropped_epoch, Unset):
            dropped_epoch = UNSET
        else:
            dropped_epoch = self.dropped_epoch

        expired_epoch: int | None | Unset
        if isinstance(self.expired_epoch, Unset):
            expired_epoch = UNSET
        else:
            expired_epoch = self.expired_epoch

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if cert_index is not UNSET:
            field_dict["cert_index"] = cert_index
        if proposal_id is not UNSET:
            field_dict["proposal_id"] = proposal_id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if deposit is not UNSET:
            field_dict["deposit"] = deposit
        if return_address is not UNSET:
            field_dict["return_address"] = return_address
        if expiration_epoch is not UNSET:
            field_dict["expiration_epoch"] = expiration_epoch
        if anchor_url is not UNSET:
            field_dict["anchor_url"] = anchor_url
        if anchor_hash is not UNSET:
            field_dict["anchor_hash"] = anchor_hash
        if status is not UNSET:
            field_dict["status"] = status
        if ratified_epoch is not UNSET:
            field_dict["ratified_epoch"] = ratified_epoch
        if enacted_epoch is not UNSET:
            field_dict["enacted_epoch"] = enacted_epoch
        if dropped_epoch is not UNSET:
            field_dict["dropped_epoch"] = dropped_epoch
        if expired_epoch is not UNSET:
            field_dict["expired_epoch"] = expired_epoch

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("tx_hash", UNSET)

        cert_index = d.pop("cert_index", UNSET)

        proposal_id = d.pop("proposal_id", UNSET)

        type_ = d.pop("type", UNSET)

        deposit = d.pop("deposit", UNSET)

        return_address = d.pop("return_address", UNSET)

        expiration_epoch = d.pop("expiration_epoch", UNSET)

        anchor_url = d.pop("anchor_url", UNSET)

        anchor_hash = d.pop("anchor_hash", UNSET)

        status = d.pop("status", UNSET)

        def _parse_ratified_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ratified_epoch = _parse_ratified_epoch(d.pop("ratified_epoch", UNSET))

        def _parse_enacted_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        enacted_epoch = _parse_enacted_epoch(d.pop("enacted_epoch", UNSET))

        def _parse_dropped_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        dropped_epoch = _parse_dropped_epoch(d.pop("dropped_epoch", UNSET))

        def _parse_expired_epoch(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expired_epoch = _parse_expired_epoch(d.pop("expired_epoch", UNSET))

        get_governance_proposals_response_200_data_item = cls(
            tx_hash=tx_hash,
            cert_index=cert_index,
            proposal_id=proposal_id,
            type_=type_,
            deposit=deposit,
            return_address=return_address,
            expiration_epoch=expiration_epoch,
            anchor_url=anchor_url,
            anchor_hash=anchor_hash,
            status=status,
            ratified_epoch=ratified_epoch,
            enacted_epoch=enacted_epoch,
            dropped_epoch=dropped_epoch,
            expired_epoch=expired_epoch,
        )

        get_governance_proposals_response_200_data_item.additional_properties = d
        return get_governance_proposals_response_200_data_item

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
