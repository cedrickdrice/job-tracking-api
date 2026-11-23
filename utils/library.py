from datetime import datetime
import re

from rest_framework.exceptions import ValidationError


def _parse_date_filter(value, parameter_name):
    if value is None:
        return None
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value) is None:
        raise ValidationError({
            parameter_name: "Invalid date. Use YYYY-MM-DD."
        })
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        raise ValidationError({
            parameter_name: "Invalid date. Use YYYY-MM-DD."
        })