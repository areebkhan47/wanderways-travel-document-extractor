from datetime import date
from decimal import Decimal
from typing import Literal

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    StrictInt,
    StrictStr,
    field_serializer,
    model_validator,
)


class TravelDocument(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )

    invoice_number: StrictStr | None

    supplier_name: StrictStr = Field(min_length=1)

    booking_reference: StrictStr = Field(min_length=1)

    issue_date: date

    travel_start_date: date

    travel_end_date: date

    passenger_count: StrictInt = Field(ge=1)

    total_amount: Decimal = Field(gt=0)

    currency: Literal["USD", "EUR", "GBP", "PKR", "AED"]

    @model_validator(mode="after")
    def validate_travel_dates(self):

        if self.travel_end_date < self.travel_start_date:
            raise ValueError(
                "Travel end date cannot be before travel start date."
            )

        return self

    @field_serializer("total_amount")
    def serialize_total_amount(self, value: Decimal) -> float:
        return float(value)