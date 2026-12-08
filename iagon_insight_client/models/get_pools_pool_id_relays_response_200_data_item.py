from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetPoolsPoolIdRelaysResponse200DataItem")


@_attrs_define
class GetPoolsPoolIdRelaysResponse200DataItem:
    """
    Attributes:
        dns (None | str | Unset):
        port (int | Unset):
        ipv4 (None | str | Unset):
        ipv6 (None | str | Unset):
        dns_srv (None | str | Unset):
    """

    dns: None | str | Unset = UNSET
    port: int | Unset = UNSET
    ipv4: None | str | Unset = UNSET
    ipv6: None | str | Unset = UNSET
    dns_srv: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dns: None | str | Unset
        if isinstance(self.dns, Unset):
            dns = UNSET
        else:
            dns = self.dns

        port = self.port

        ipv4: None | str | Unset
        if isinstance(self.ipv4, Unset):
            ipv4 = UNSET
        else:
            ipv4 = self.ipv4

        ipv6: None | str | Unset
        if isinstance(self.ipv6, Unset):
            ipv6 = UNSET
        else:
            ipv6 = self.ipv6

        dns_srv: None | str | Unset
        if isinstance(self.dns_srv, Unset):
            dns_srv = UNSET
        else:
            dns_srv = self.dns_srv

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dns is not UNSET:
            field_dict["dns"] = dns
        if port is not UNSET:
            field_dict["port"] = port
        if ipv4 is not UNSET:
            field_dict["ipv4"] = ipv4
        if ipv6 is not UNSET:
            field_dict["ipv6"] = ipv6
        if dns_srv is not UNSET:
            field_dict["dns_srv"] = dns_srv

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_dns(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns = _parse_dns(d.pop("dns", UNSET))

        port = d.pop("port", UNSET)

        def _parse_ipv4(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ipv4 = _parse_ipv4(d.pop("ipv4", UNSET))

        def _parse_ipv6(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ipv6 = _parse_ipv6(d.pop("ipv6", UNSET))

        def _parse_dns_srv(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dns_srv = _parse_dns_srv(d.pop("dns_srv", UNSET))

        get_pools_pool_id_relays_response_200_data_item = cls(
            dns=dns,
            port=port,
            ipv4=ipv4,
            ipv6=ipv6,
            dns_srv=dns_srv,
        )

        get_pools_pool_id_relays_response_200_data_item.additional_properties = d
        return get_pools_pool_id_relays_response_200_data_item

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
