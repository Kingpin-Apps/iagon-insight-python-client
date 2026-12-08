from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_epochs_latest_response_200_data_network import GetEpochsLatestResponse200DataNetwork
    from ..models.get_epochs_latest_response_200_data_params import GetEpochsLatestResponse200DataParams
    from ..models.get_epochs_latest_response_200_data_tip import GetEpochsLatestResponse200DataTip


T = TypeVar("T", bound="GetEpochsLatestResponse200Data")


@_attrs_define
class GetEpochsLatestResponse200Data:
    """
    Attributes:
        tip (GetEpochsLatestResponse200DataTip | Unset):
        network (GetEpochsLatestResponse200DataNetwork | Unset):
        params (GetEpochsLatestResponse200DataParams | Unset):
    """

    tip: GetEpochsLatestResponse200DataTip | Unset = UNSET
    network: GetEpochsLatestResponse200DataNetwork | Unset = UNSET
    params: GetEpochsLatestResponse200DataParams | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tip: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tip, Unset):
            tip = self.tip.to_dict()

        network: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.to_dict()

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tip is not UNSET:
            field_dict["tip"] = tip
        if network is not UNSET:
            field_dict["network"] = network
        if params is not UNSET:
            field_dict["params"] = params

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_epochs_latest_response_200_data_network import GetEpochsLatestResponse200DataNetwork
        from ..models.get_epochs_latest_response_200_data_params import GetEpochsLatestResponse200DataParams
        from ..models.get_epochs_latest_response_200_data_tip import GetEpochsLatestResponse200DataTip

        d = dict(src_dict)
        _tip = d.pop("tip", UNSET)
        tip: GetEpochsLatestResponse200DataTip | Unset
        if isinstance(_tip, Unset):
            tip = UNSET
        else:
            tip = GetEpochsLatestResponse200DataTip.from_dict(_tip)

        _network = d.pop("network", UNSET)
        network: GetEpochsLatestResponse200DataNetwork | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = GetEpochsLatestResponse200DataNetwork.from_dict(_network)

        _params = d.pop("params", UNSET)
        params: GetEpochsLatestResponse200DataParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = GetEpochsLatestResponse200DataParams.from_dict(_params)

        get_epochs_latest_response_200_data = cls(
            tip=tip,
            network=network,
            params=params,
        )

        get_epochs_latest_response_200_data.additional_properties = d
        return get_epochs_latest_response_200_data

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
