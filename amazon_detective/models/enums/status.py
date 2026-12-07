from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """The current membership status of the member account. The status can have one of the following values: INVITED -
    For invited accounts only. Indicates that the member was sent an invitation but has not yet responded.
    VERIFICATION_IN_PROGRESS - For invited accounts only, indicates that Detective is verifying that the account
    identifier and email address provided for the member account match. If they do match, then Detective sends the
    invitation. If the email address and account identifier don't match, then the member cannot be added to the behavior
    graph. For organization accounts in the organiza"""

    INVITED = "INVITED"
    VERIFICATION_IN_PROGRESS = "VERIFICATION_IN_PROGRESS"
    VERIFICATION_FAILED = "VERIFICATION_FAILED"
    ENABLED = "ENABLED"
    ACCEPTED_BUT_DISABLED = "ACCEPTED_BUT_DISABLED"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
