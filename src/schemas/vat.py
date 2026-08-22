VAT_RESPONSE_SCHEMA = {
    "type": "object",
    "required": ["valid", "vat_number", "country_code"],
    "properties": {
        "valid": {"type": "boolean"},
        "vat_number": {"type": "string", "minLength": 1},
        "country_code": {"type": "string", "minLength": 2, "maxLength": 2},
        "name": {"type": ["string", "null"]},
        "address": {"type": "string"},
    },
    "additionalProperties": True,
}

RATES_RESPONSE_SCHEMA = {
    "type": "object",
    "required": ["date", "base", "rates"],
    "properties": {
        "date": {"type": "string", "pattern": r"^\d{4}-\d{2}-\d{2}$"},
        "base": {"type": "string", "minLength": 3, "maxLength": 3},
        "rates": {
            "type": "object",
            "minProperties": 1,
            "additionalProperties": {"type": "number"},
        },
    },
    "additionalProperties": False,
}

CURRENCY_ENTRY_SCHEMA = {
    "type": "object",
    "required": ["name", "symbol"],
    "properties": {
        "name": {"type": "string"},
        "symbol": {"type": "string"},
        "numeric_code": {"type": "string"},
        "currency_symbol": {"type": ["string", "null"]},
        "decimal_places": {"type": "integer"},
        "countries": {"type": "array", "items": {"type": "string"}},
    },
    "additionalProperties": True,
}

GEOLOCATE_SCHEMA = {
    "type": "object",
    "required": ["country_code", "name", "ip"],
    "properties": {
        "iso2": {"type": "string"},
        "iso3": {"type": "string"},
        "country_code": {"type": "string"},
        "name": {"type": "string"},
        "ip": {"type": "string"},
        "currency": {"type": "string"},
    },
    "additionalProperties": True,
}

ERROR_SCHEMA = {
    "type": "object",
    "required": ["detail"],
    "properties": {
        "detail": {"type": "string", "minLength": 1},
    },
    "additionalProperties": True,
}
