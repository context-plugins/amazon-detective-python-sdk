from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flagged_ip_address_detail import FlaggedIpAddressDetail, FlaggedIpAddressDetailDict
from .impossible_travel_detail import ImpossibleTravelDetail, ImpossibleTravelDetailDict
from .new_aso_detail import NewAsoDetail, NewAsoDetailDict
from .new_geolocation_detail import NewGeolocationDetail, NewGeolocationDetailDict
from .new_user_agent_detail import NewUserAgentDetail, NewUserAgentDetailDict
from .related_finding_detail import RelatedFindingDetail, RelatedFindingDetailDict
from .related_finding_group_detail import RelatedFindingGroupDetail, RelatedFindingGroupDetailDict
from .tt_ps_observed_detail import TtPsObservedDetail, TtPsObservedDetailDict


class IndicatorDetail(SdkBaseModel):
    ttps_observed_detail: Optional[TtPsObservedDetail] = Field(default=UNSET, alias="TTPsObservedDetail")
    impossible_travel_detail: Optional[ImpossibleTravelDetail] = Field(default=UNSET, alias="ImpossibleTravelDetail")
    flagged_ip_address_detail: Optional[FlaggedIpAddressDetail] = Field(default=UNSET, alias="FlaggedIpAddressDetail")
    new_geolocation_detail: Optional[NewGeolocationDetail] = Field(default=UNSET, alias="NewGeolocationDetail")
    new_aso_detail: Optional[NewAsoDetail] = Field(default=UNSET, alias="NewAsoDetail")
    new_user_agent_detail: Optional[NewUserAgentDetail] = Field(default=UNSET, alias="NewUserAgentDetail")
    related_finding_detail: Optional[RelatedFindingDetail] = Field(default=UNSET, alias="RelatedFindingDetail")
    related_finding_group_detail: Optional[RelatedFindingGroupDetail] = Field(
        default=UNSET, alias="RelatedFindingGroupDetail"
    )


class IndicatorDetailDict(TypedDict):
    ttps_observed_detail: NotRequired[TtPsObservedDetailDict]
    impossible_travel_detail: NotRequired[ImpossibleTravelDetailDict]
    flagged_ip_address_detail: NotRequired[FlaggedIpAddressDetailDict]
    new_geolocation_detail: NotRequired[NewGeolocationDetailDict]
    new_aso_detail: NotRequired[NewAsoDetailDict]
    new_user_agent_detail: NotRequired[NewUserAgentDetailDict]
    related_finding_detail: NotRequired[RelatedFindingDetailDict]
    related_finding_group_detail: NotRequired[RelatedFindingGroupDetailDict]
