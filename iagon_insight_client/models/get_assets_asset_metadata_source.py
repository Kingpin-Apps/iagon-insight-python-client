from enum import StrEnum


class GetAssetsAssetMetadataSource(StrEnum):
    AUTO = "auto"
    CIP25 = "cip25"
    CIP68 = "cip68"
    REGISTRY = "registry"

    def __str__(self) -> str:
        return str(self.value)
