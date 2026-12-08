from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_epochs_number_parameters_response_200_data_parameters_cost_models_type_0 import (
        GetEpochsNumberParametersResponse200DataParametersCostModelsType0,
    )


T = TypeVar("T", bound="GetEpochsNumberParametersResponse200DataParameters")


@_attrs_define
class GetEpochsNumberParametersResponse200DataParameters:
    """
    Attributes:
        coins_per_utxo_size (int | Unset):
        collateral_percent (int | Unset):
        committee_max_term_length (int | Unset):
        committee_min_size (int | Unset):
        decentralisation (int | Unset):
        drep_activity (int | Unset):
        drep_deposit (int | Unset):
        dvt_committee_no_confidence (float | Unset):
        dvt_committee_normal (float | Unset):
        dvt_hard_fork_initiation (float | Unset):
        dvt_motion_no_confidence (float | Unset):
        dvt_p_p_economic_group (float | Unset):
        dvt_p_p_gov_group (float | Unset):
        dvt_p_p_network_group (float | Unset):
        dvt_p_p_technical_group (float | Unset):
        dvt_treasury_withdrawal (float | Unset):
        dvt_update_to_constitution (float | Unset):
        epoch_no (int | Unset):
        extra_entropy (None | str | Unset):
        gov_action_deposit (int | Unset):
        gov_action_lifetime (int | Unset):
        influence (float | Unset):
        key_deposit (int | Unset):
        max_bh_size (int | Unset):
        max_block_ex_mem (int | Unset):
        max_block_ex_steps (int | Unset):
        max_block_size (int | Unset):
        max_collateral_inputs (int | Unset):
        max_epoch (int | Unset):
        max_tx_ex_mem (int | Unset):
        max_tx_ex_steps (int | Unset):
        max_tx_size (int | Unset):
        max_val_size (int | Unset):
        min_fee_a (int | Unset):
        min_fee_b (int | Unset):
        min_fee_ref_script_cost_per_byte (int | Unset):
        min_pool_cost (int | Unset):
        min_utxo_value (int | Unset):
        monetary_expand_rate (float | Unset):
        nonce (str | Unset):
        optimal_pool_count (int | Unset):
        pool_deposit (int | Unset):
        price_mem (float | Unset):
        price_step (float | Unset):
        protocol_major (int | Unset):
        protocol_minor (int | Unset):
        pvt_committee_no_confidence (float | Unset):
        pvt_committee_normal (float | Unset):
        pvt_hard_fork_initiation (float | Unset):
        pvt_motion_no_confidence (float | Unset):
        pvtpp_security_group (float | Unset):
        treasury_growth_rate (float | Unset):
        cost_models (GetEpochsNumberParametersResponse200DataParametersCostModelsType0 | None | Unset): Ledger-ordered
            Plutus cost models, with costModels=true.
    """

    coins_per_utxo_size: int | Unset = UNSET
    collateral_percent: int | Unset = UNSET
    committee_max_term_length: int | Unset = UNSET
    committee_min_size: int | Unset = UNSET
    decentralisation: int | Unset = UNSET
    drep_activity: int | Unset = UNSET
    drep_deposit: int | Unset = UNSET
    dvt_committee_no_confidence: float | Unset = UNSET
    dvt_committee_normal: float | Unset = UNSET
    dvt_hard_fork_initiation: float | Unset = UNSET
    dvt_motion_no_confidence: float | Unset = UNSET
    dvt_p_p_economic_group: float | Unset = UNSET
    dvt_p_p_gov_group: float | Unset = UNSET
    dvt_p_p_network_group: float | Unset = UNSET
    dvt_p_p_technical_group: float | Unset = UNSET
    dvt_treasury_withdrawal: float | Unset = UNSET
    dvt_update_to_constitution: float | Unset = UNSET
    epoch_no: int | Unset = UNSET
    extra_entropy: None | str | Unset = UNSET
    gov_action_deposit: int | Unset = UNSET
    gov_action_lifetime: int | Unset = UNSET
    influence: float | Unset = UNSET
    key_deposit: int | Unset = UNSET
    max_bh_size: int | Unset = UNSET
    max_block_ex_mem: int | Unset = UNSET
    max_block_ex_steps: int | Unset = UNSET
    max_block_size: int | Unset = UNSET
    max_collateral_inputs: int | Unset = UNSET
    max_epoch: int | Unset = UNSET
    max_tx_ex_mem: int | Unset = UNSET
    max_tx_ex_steps: int | Unset = UNSET
    max_tx_size: int | Unset = UNSET
    max_val_size: int | Unset = UNSET
    min_fee_a: int | Unset = UNSET
    min_fee_b: int | Unset = UNSET
    min_fee_ref_script_cost_per_byte: int | Unset = UNSET
    min_pool_cost: int | Unset = UNSET
    min_utxo_value: int | Unset = UNSET
    monetary_expand_rate: float | Unset = UNSET
    nonce: str | Unset = UNSET
    optimal_pool_count: int | Unset = UNSET
    pool_deposit: int | Unset = UNSET
    price_mem: float | Unset = UNSET
    price_step: float | Unset = UNSET
    protocol_major: int | Unset = UNSET
    protocol_minor: int | Unset = UNSET
    pvt_committee_no_confidence: float | Unset = UNSET
    pvt_committee_normal: float | Unset = UNSET
    pvt_hard_fork_initiation: float | Unset = UNSET
    pvt_motion_no_confidence: float | Unset = UNSET
    pvtpp_security_group: float | Unset = UNSET
    treasury_growth_rate: float | Unset = UNSET
    cost_models: GetEpochsNumberParametersResponse200DataParametersCostModelsType0 | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_epochs_number_parameters_response_200_data_parameters_cost_models_type_0 import (
            GetEpochsNumberParametersResponse200DataParametersCostModelsType0,
        )

        coins_per_utxo_size = self.coins_per_utxo_size

        collateral_percent = self.collateral_percent

        committee_max_term_length = self.committee_max_term_length

        committee_min_size = self.committee_min_size

        decentralisation = self.decentralisation

        drep_activity = self.drep_activity

        drep_deposit = self.drep_deposit

        dvt_committee_no_confidence = self.dvt_committee_no_confidence

        dvt_committee_normal = self.dvt_committee_normal

        dvt_hard_fork_initiation = self.dvt_hard_fork_initiation

        dvt_motion_no_confidence = self.dvt_motion_no_confidence

        dvt_p_p_economic_group = self.dvt_p_p_economic_group

        dvt_p_p_gov_group = self.dvt_p_p_gov_group

        dvt_p_p_network_group = self.dvt_p_p_network_group

        dvt_p_p_technical_group = self.dvt_p_p_technical_group

        dvt_treasury_withdrawal = self.dvt_treasury_withdrawal

        dvt_update_to_constitution = self.dvt_update_to_constitution

        epoch_no = self.epoch_no

        extra_entropy: None | str | Unset
        if isinstance(self.extra_entropy, Unset):
            extra_entropy = UNSET
        else:
            extra_entropy = self.extra_entropy

        gov_action_deposit = self.gov_action_deposit

        gov_action_lifetime = self.gov_action_lifetime

        influence = self.influence

        key_deposit = self.key_deposit

        max_bh_size = self.max_bh_size

        max_block_ex_mem = self.max_block_ex_mem

        max_block_ex_steps = self.max_block_ex_steps

        max_block_size = self.max_block_size

        max_collateral_inputs = self.max_collateral_inputs

        max_epoch = self.max_epoch

        max_tx_ex_mem = self.max_tx_ex_mem

        max_tx_ex_steps = self.max_tx_ex_steps

        max_tx_size = self.max_tx_size

        max_val_size = self.max_val_size

        min_fee_a = self.min_fee_a

        min_fee_b = self.min_fee_b

        min_fee_ref_script_cost_per_byte = self.min_fee_ref_script_cost_per_byte

        min_pool_cost = self.min_pool_cost

        min_utxo_value = self.min_utxo_value

        monetary_expand_rate = self.monetary_expand_rate

        nonce = self.nonce

        optimal_pool_count = self.optimal_pool_count

        pool_deposit = self.pool_deposit

        price_mem = self.price_mem

        price_step = self.price_step

        protocol_major = self.protocol_major

        protocol_minor = self.protocol_minor

        pvt_committee_no_confidence = self.pvt_committee_no_confidence

        pvt_committee_normal = self.pvt_committee_normal

        pvt_hard_fork_initiation = self.pvt_hard_fork_initiation

        pvt_motion_no_confidence = self.pvt_motion_no_confidence

        pvtpp_security_group = self.pvtpp_security_group

        treasury_growth_rate = self.treasury_growth_rate

        cost_models: dict[str, Any] | None | Unset
        if isinstance(self.cost_models, Unset):
            cost_models = UNSET
        elif isinstance(self.cost_models, GetEpochsNumberParametersResponse200DataParametersCostModelsType0):
            cost_models = self.cost_models.to_dict()
        else:
            cost_models = self.cost_models

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if coins_per_utxo_size is not UNSET:
            field_dict["coins_per_utxo_size"] = coins_per_utxo_size
        if collateral_percent is not UNSET:
            field_dict["collateral_percent"] = collateral_percent
        if committee_max_term_length is not UNSET:
            field_dict["committee_max_term_length"] = committee_max_term_length
        if committee_min_size is not UNSET:
            field_dict["committee_min_size"] = committee_min_size
        if decentralisation is not UNSET:
            field_dict["decentralisation"] = decentralisation
        if drep_activity is not UNSET:
            field_dict["drep_activity"] = drep_activity
        if drep_deposit is not UNSET:
            field_dict["drep_deposit"] = drep_deposit
        if dvt_committee_no_confidence is not UNSET:
            field_dict["dvt_committee_no_confidence"] = dvt_committee_no_confidence
        if dvt_committee_normal is not UNSET:
            field_dict["dvt_committee_normal"] = dvt_committee_normal
        if dvt_hard_fork_initiation is not UNSET:
            field_dict["dvt_hard_fork_initiation"] = dvt_hard_fork_initiation
        if dvt_motion_no_confidence is not UNSET:
            field_dict["dvt_motion_no_confidence"] = dvt_motion_no_confidence
        if dvt_p_p_economic_group is not UNSET:
            field_dict["dvt_p_p_economic_group"] = dvt_p_p_economic_group
        if dvt_p_p_gov_group is not UNSET:
            field_dict["dvt_p_p_gov_group"] = dvt_p_p_gov_group
        if dvt_p_p_network_group is not UNSET:
            field_dict["dvt_p_p_network_group"] = dvt_p_p_network_group
        if dvt_p_p_technical_group is not UNSET:
            field_dict["dvt_p_p_technical_group"] = dvt_p_p_technical_group
        if dvt_treasury_withdrawal is not UNSET:
            field_dict["dvt_treasury_withdrawal"] = dvt_treasury_withdrawal
        if dvt_update_to_constitution is not UNSET:
            field_dict["dvt_update_to_constitution"] = dvt_update_to_constitution
        if epoch_no is not UNSET:
            field_dict["epoch_no"] = epoch_no
        if extra_entropy is not UNSET:
            field_dict["extra_entropy"] = extra_entropy
        if gov_action_deposit is not UNSET:
            field_dict["gov_action_deposit"] = gov_action_deposit
        if gov_action_lifetime is not UNSET:
            field_dict["gov_action_lifetime"] = gov_action_lifetime
        if influence is not UNSET:
            field_dict["influence"] = influence
        if key_deposit is not UNSET:
            field_dict["key_deposit"] = key_deposit
        if max_bh_size is not UNSET:
            field_dict["max_bh_size"] = max_bh_size
        if max_block_ex_mem is not UNSET:
            field_dict["max_block_ex_mem"] = max_block_ex_mem
        if max_block_ex_steps is not UNSET:
            field_dict["max_block_ex_steps"] = max_block_ex_steps
        if max_block_size is not UNSET:
            field_dict["max_block_size"] = max_block_size
        if max_collateral_inputs is not UNSET:
            field_dict["max_collateral_inputs"] = max_collateral_inputs
        if max_epoch is not UNSET:
            field_dict["max_epoch"] = max_epoch
        if max_tx_ex_mem is not UNSET:
            field_dict["max_tx_ex_mem"] = max_tx_ex_mem
        if max_tx_ex_steps is not UNSET:
            field_dict["max_tx_ex_steps"] = max_tx_ex_steps
        if max_tx_size is not UNSET:
            field_dict["max_tx_size"] = max_tx_size
        if max_val_size is not UNSET:
            field_dict["max_val_size"] = max_val_size
        if min_fee_a is not UNSET:
            field_dict["min_fee_a"] = min_fee_a
        if min_fee_b is not UNSET:
            field_dict["min_fee_b"] = min_fee_b
        if min_fee_ref_script_cost_per_byte is not UNSET:
            field_dict["min_fee_ref_script_cost_per_byte"] = min_fee_ref_script_cost_per_byte
        if min_pool_cost is not UNSET:
            field_dict["min_pool_cost"] = min_pool_cost
        if min_utxo_value is not UNSET:
            field_dict["min_utxo_value"] = min_utxo_value
        if monetary_expand_rate is not UNSET:
            field_dict["monetary_expand_rate"] = monetary_expand_rate
        if nonce is not UNSET:
            field_dict["nonce"] = nonce
        if optimal_pool_count is not UNSET:
            field_dict["optimal_pool_count"] = optimal_pool_count
        if pool_deposit is not UNSET:
            field_dict["pool_deposit"] = pool_deposit
        if price_mem is not UNSET:
            field_dict["price_mem"] = price_mem
        if price_step is not UNSET:
            field_dict["price_step"] = price_step
        if protocol_major is not UNSET:
            field_dict["protocol_major"] = protocol_major
        if protocol_minor is not UNSET:
            field_dict["protocol_minor"] = protocol_minor
        if pvt_committee_no_confidence is not UNSET:
            field_dict["pvt_committee_no_confidence"] = pvt_committee_no_confidence
        if pvt_committee_normal is not UNSET:
            field_dict["pvt_committee_normal"] = pvt_committee_normal
        if pvt_hard_fork_initiation is not UNSET:
            field_dict["pvt_hard_fork_initiation"] = pvt_hard_fork_initiation
        if pvt_motion_no_confidence is not UNSET:
            field_dict["pvt_motion_no_confidence"] = pvt_motion_no_confidence
        if pvtpp_security_group is not UNSET:
            field_dict["pvtpp_security_group"] = pvtpp_security_group
        if treasury_growth_rate is not UNSET:
            field_dict["treasury_growth_rate"] = treasury_growth_rate
        if cost_models is not UNSET:
            field_dict["cost_models"] = cost_models

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_epochs_number_parameters_response_200_data_parameters_cost_models_type_0 import (
            GetEpochsNumberParametersResponse200DataParametersCostModelsType0,
        )

        d = dict(src_dict)
        coins_per_utxo_size = d.pop("coins_per_utxo_size", UNSET)

        collateral_percent = d.pop("collateral_percent", UNSET)

        committee_max_term_length = d.pop("committee_max_term_length", UNSET)

        committee_min_size = d.pop("committee_min_size", UNSET)

        decentralisation = d.pop("decentralisation", UNSET)

        drep_activity = d.pop("drep_activity", UNSET)

        drep_deposit = d.pop("drep_deposit", UNSET)

        dvt_committee_no_confidence = d.pop("dvt_committee_no_confidence", UNSET)

        dvt_committee_normal = d.pop("dvt_committee_normal", UNSET)

        dvt_hard_fork_initiation = d.pop("dvt_hard_fork_initiation", UNSET)

        dvt_motion_no_confidence = d.pop("dvt_motion_no_confidence", UNSET)

        dvt_p_p_economic_group = d.pop("dvt_p_p_economic_group", UNSET)

        dvt_p_p_gov_group = d.pop("dvt_p_p_gov_group", UNSET)

        dvt_p_p_network_group = d.pop("dvt_p_p_network_group", UNSET)

        dvt_p_p_technical_group = d.pop("dvt_p_p_technical_group", UNSET)

        dvt_treasury_withdrawal = d.pop("dvt_treasury_withdrawal", UNSET)

        dvt_update_to_constitution = d.pop("dvt_update_to_constitution", UNSET)

        epoch_no = d.pop("epoch_no", UNSET)

        def _parse_extra_entropy(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        extra_entropy = _parse_extra_entropy(d.pop("extra_entropy", UNSET))

        gov_action_deposit = d.pop("gov_action_deposit", UNSET)

        gov_action_lifetime = d.pop("gov_action_lifetime", UNSET)

        influence = d.pop("influence", UNSET)

        key_deposit = d.pop("key_deposit", UNSET)

        max_bh_size = d.pop("max_bh_size", UNSET)

        max_block_ex_mem = d.pop("max_block_ex_mem", UNSET)

        max_block_ex_steps = d.pop("max_block_ex_steps", UNSET)

        max_block_size = d.pop("max_block_size", UNSET)

        max_collateral_inputs = d.pop("max_collateral_inputs", UNSET)

        max_epoch = d.pop("max_epoch", UNSET)

        max_tx_ex_mem = d.pop("max_tx_ex_mem", UNSET)

        max_tx_ex_steps = d.pop("max_tx_ex_steps", UNSET)

        max_tx_size = d.pop("max_tx_size", UNSET)

        max_val_size = d.pop("max_val_size", UNSET)

        min_fee_a = d.pop("min_fee_a", UNSET)

        min_fee_b = d.pop("min_fee_b", UNSET)

        min_fee_ref_script_cost_per_byte = d.pop("min_fee_ref_script_cost_per_byte", UNSET)

        min_pool_cost = d.pop("min_pool_cost", UNSET)

        min_utxo_value = d.pop("min_utxo_value", UNSET)

        monetary_expand_rate = d.pop("monetary_expand_rate", UNSET)

        nonce = d.pop("nonce", UNSET)

        optimal_pool_count = d.pop("optimal_pool_count", UNSET)

        pool_deposit = d.pop("pool_deposit", UNSET)

        price_mem = d.pop("price_mem", UNSET)

        price_step = d.pop("price_step", UNSET)

        protocol_major = d.pop("protocol_major", UNSET)

        protocol_minor = d.pop("protocol_minor", UNSET)

        pvt_committee_no_confidence = d.pop("pvt_committee_no_confidence", UNSET)

        pvt_committee_normal = d.pop("pvt_committee_normal", UNSET)

        pvt_hard_fork_initiation = d.pop("pvt_hard_fork_initiation", UNSET)

        pvt_motion_no_confidence = d.pop("pvt_motion_no_confidence", UNSET)

        pvtpp_security_group = d.pop("pvtpp_security_group", UNSET)

        treasury_growth_rate = d.pop("treasury_growth_rate", UNSET)

        def _parse_cost_models(
            data: object,
        ) -> GetEpochsNumberParametersResponse200DataParametersCostModelsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cost_models_type_0 = GetEpochsNumberParametersResponse200DataParametersCostModelsType0.from_dict(data)

                return cost_models_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GetEpochsNumberParametersResponse200DataParametersCostModelsType0 | None | Unset, data)

        cost_models = _parse_cost_models(d.pop("cost_models", UNSET))

        get_epochs_number_parameters_response_200_data_parameters = cls(
            coins_per_utxo_size=coins_per_utxo_size,
            collateral_percent=collateral_percent,
            committee_max_term_length=committee_max_term_length,
            committee_min_size=committee_min_size,
            decentralisation=decentralisation,
            drep_activity=drep_activity,
            drep_deposit=drep_deposit,
            dvt_committee_no_confidence=dvt_committee_no_confidence,
            dvt_committee_normal=dvt_committee_normal,
            dvt_hard_fork_initiation=dvt_hard_fork_initiation,
            dvt_motion_no_confidence=dvt_motion_no_confidence,
            dvt_p_p_economic_group=dvt_p_p_economic_group,
            dvt_p_p_gov_group=dvt_p_p_gov_group,
            dvt_p_p_network_group=dvt_p_p_network_group,
            dvt_p_p_technical_group=dvt_p_p_technical_group,
            dvt_treasury_withdrawal=dvt_treasury_withdrawal,
            dvt_update_to_constitution=dvt_update_to_constitution,
            epoch_no=epoch_no,
            extra_entropy=extra_entropy,
            gov_action_deposit=gov_action_deposit,
            gov_action_lifetime=gov_action_lifetime,
            influence=influence,
            key_deposit=key_deposit,
            max_bh_size=max_bh_size,
            max_block_ex_mem=max_block_ex_mem,
            max_block_ex_steps=max_block_ex_steps,
            max_block_size=max_block_size,
            max_collateral_inputs=max_collateral_inputs,
            max_epoch=max_epoch,
            max_tx_ex_mem=max_tx_ex_mem,
            max_tx_ex_steps=max_tx_ex_steps,
            max_tx_size=max_tx_size,
            max_val_size=max_val_size,
            min_fee_a=min_fee_a,
            min_fee_b=min_fee_b,
            min_fee_ref_script_cost_per_byte=min_fee_ref_script_cost_per_byte,
            min_pool_cost=min_pool_cost,
            min_utxo_value=min_utxo_value,
            monetary_expand_rate=monetary_expand_rate,
            nonce=nonce,
            optimal_pool_count=optimal_pool_count,
            pool_deposit=pool_deposit,
            price_mem=price_mem,
            price_step=price_step,
            protocol_major=protocol_major,
            protocol_minor=protocol_minor,
            pvt_committee_no_confidence=pvt_committee_no_confidence,
            pvt_committee_normal=pvt_committee_normal,
            pvt_hard_fork_initiation=pvt_hard_fork_initiation,
            pvt_motion_no_confidence=pvt_motion_no_confidence,
            pvtpp_security_group=pvtpp_security_group,
            treasury_growth_rate=treasury_growth_rate,
            cost_models=cost_models,
        )

        get_epochs_number_parameters_response_200_data_parameters.additional_properties = d
        return get_epochs_number_parameters_response_200_data_parameters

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
