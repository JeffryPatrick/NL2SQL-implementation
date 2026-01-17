AGG_MAP = {
    "count": "COUNT",
    "avg": "AVG",
    "average": "AVG",
    "smallest": "MIN",
    "largest": "MAX",
    "lowest": "MIN",
    "greatest": "MAX",
    "maximum": "MAX",
    "minimum": "MIN",
    "max": "MAX",
    "min": "MIN",
    "sum": "SUM",
    "total": "SUM",
}


def detect_aggregate(tokens):
    for t in tokens:
        if t in AGG_MAP:
            return AGG_MAP[t]

    return None


def detect_group_by(tokens, schema):
    if "by" in tokens:
        idx = tokens.index("by")
        group_col = tokens[idx + 1]
        for table, cols in schema.items():
            if group_col in cols:
                return table, group_col

    return None, None
