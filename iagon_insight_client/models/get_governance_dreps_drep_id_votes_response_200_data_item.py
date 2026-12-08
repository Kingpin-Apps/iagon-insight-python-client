from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetGovernanceDrepsDrepIdVotesResponse200DataItem")


@_attrs_define
class GetGovernanceDrepsDrepIdVotesResponse200DataItem:
    """
    Attributes:
        tx_hash (str | Unset):
        voter_role (str | Unset):
        vote (str | Unset):
        proposal_tx_hash (str | Unset):
        proposal_index (int | Unset):
        proposal_type (str | Unset):
    """

    tx_hash: str | Unset = UNSET
    voter_role: str | Unset = UNSET
    vote: str | Unset = UNSET
    proposal_tx_hash: str | Unset = UNSET
    proposal_index: int | Unset = UNSET
    proposal_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tx_hash = self.tx_hash

        voter_role = self.voter_role

        vote = self.vote

        proposal_tx_hash = self.proposal_tx_hash

        proposal_index = self.proposal_index

        proposal_type = self.proposal_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tx_hash is not UNSET:
            field_dict["tx_hash"] = tx_hash
        if voter_role is not UNSET:
            field_dict["voter_role"] = voter_role
        if vote is not UNSET:
            field_dict["vote"] = vote
        if proposal_tx_hash is not UNSET:
            field_dict["proposal_tx_hash"] = proposal_tx_hash
        if proposal_index is not UNSET:
            field_dict["proposal_index"] = proposal_index
        if proposal_type is not UNSET:
            field_dict["proposal_type"] = proposal_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tx_hash = d.pop("tx_hash", UNSET)

        voter_role = d.pop("voter_role", UNSET)

        vote = d.pop("vote", UNSET)

        proposal_tx_hash = d.pop("proposal_tx_hash", UNSET)

        proposal_index = d.pop("proposal_index", UNSET)

        proposal_type = d.pop("proposal_type", UNSET)

        get_governance_dreps_drep_id_votes_response_200_data_item = cls(
            tx_hash=tx_hash,
            voter_role=voter_role,
            vote=vote,
            proposal_tx_hash=proposal_tx_hash,
            proposal_index=proposal_index,
            proposal_type=proposal_type,
        )

        get_governance_dreps_drep_id_votes_response_200_data_item.additional_properties = d
        return get_governance_dreps_drep_id_votes_response_200_data_item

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
