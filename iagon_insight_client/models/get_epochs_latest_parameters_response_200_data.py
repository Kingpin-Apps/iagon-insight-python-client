from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_epochs_latest_parameters_response_200_data_parameters import (
        GetEpochsLatestParametersResponse200DataParameters,
    )


T = TypeVar("T", bound="GetEpochsLatestParametersResponse200Data")


@_attrs_define
class GetEpochsLatestParametersResponse200Data:
    """
    Attributes:
        epoch (int | Unset):
        parameters (GetEpochsLatestParametersResponse200DataParameters | Unset):
    """

    epoch: int | Unset = UNSET
    parameters: GetEpochsLatestParametersResponse200DataParameters | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        epoch = self.epoch

        parameters: dict[str, Any] | Unset = UNSET
        if not isinstance(self.parameters, Unset):
            parameters = self.parameters.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if epoch is not UNSET:
            field_dict["epoch"] = epoch
        if parameters is not UNSET:
            field_dict["parameters"] = parameters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_epochs_latest_parameters_response_200_data_parameters import (
            GetEpochsLatestParametersResponse200DataParameters,
        )

        d = dict(src_dict)
        epoch = d.pop("epoch", UNSET)

        _parameters = d.pop("parameters", UNSET)
        parameters: GetEpochsLatestParametersResponse200DataParameters | Unset
        if isinstance(_parameters, Unset):
            parameters = UNSET
        else:
            parameters = GetEpochsLatestParametersResponse200DataParameters.from_dict(_parameters)

        get_epochs_latest_parameters_response_200_data = cls(
            epoch=epoch,
            parameters=parameters,
        )

        get_epochs_latest_parameters_response_200_data.additional_properties = d
        return get_epochs_latest_parameters_response_200_data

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
