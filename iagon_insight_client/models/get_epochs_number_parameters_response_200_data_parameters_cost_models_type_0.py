from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetEpochsNumberParametersResponse200DataParametersCostModelsType0")


@_attrs_define
class GetEpochsNumberParametersResponse200DataParametersCostModelsType0:
    """Ledger-ordered Plutus cost models, with costModels=true.

    Attributes:
        plutus_v1 (list[int] | Unset):
        plutus_v2 (list[int] | Unset):
        plutus_v3 (list[int] | Unset):
    """

    plutus_v1: list[int] | Unset = UNSET
    plutus_v2: list[int] | Unset = UNSET
    plutus_v3: list[int] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        plutus_v1: list[int] | Unset = UNSET
        if not isinstance(self.plutus_v1, Unset):
            plutus_v1 = self.plutus_v1

        plutus_v2: list[int] | Unset = UNSET
        if not isinstance(self.plutus_v2, Unset):
            plutus_v2 = self.plutus_v2

        plutus_v3: list[int] | Unset = UNSET
        if not isinstance(self.plutus_v3, Unset):
            plutus_v3 = self.plutus_v3

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if plutus_v1 is not UNSET:
            field_dict["PlutusV1"] = plutus_v1
        if plutus_v2 is not UNSET:
            field_dict["PlutusV2"] = plutus_v2
        if plutus_v3 is not UNSET:
            field_dict["PlutusV3"] = plutus_v3

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        plutus_v1 = cast(list[int], d.pop("PlutusV1", UNSET))

        plutus_v2 = cast(list[int], d.pop("PlutusV2", UNSET))

        plutus_v3 = cast(list[int], d.pop("PlutusV3", UNSET))

        get_epochs_number_parameters_response_200_data_parameters_cost_models_type_0 = cls(
            plutus_v1=plutus_v1,
            plutus_v2=plutus_v2,
            plutus_v3=plutus_v3,
        )

        get_epochs_number_parameters_response_200_data_parameters_cost_models_type_0.additional_properties = d
        return get_epochs_number_parameters_response_200_data_parameters_cost_models_type_0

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
