# SELECT | SELECT_WHERE | JOIN
def _build_select(intent, tables, columns, joins, where_clause):
    # SELECT
    select_part = ", ".join(columns) if columns else "*"
    query = f"SELECT {select_part}"

    # FROM
    base_table = tables[0]
    query += f" FROM {base_table}"

    # JOIN
    used_tables = {base_table}

    if joins:
        for left, right, left_col, right_col in joins:
            if left in used_tables and right not in used_tables:
                query += (
                    f" JOIN {right}"
                    f" ON {left}.{left_col} = {right}.{right_col} "
                )
                used_tables.add(right)

    # WHERE
    if intent == "SELECT_WHERE":
        if not where_clause:
            raise ValueError("WHERE clause requires for SELECT_WHERE")

        table, cols, op, val = where_clause

        if isinstance(val, str) and not val.isdigit():
            val = f"'{val}'"

        query += f" WHERE {table}.{cols} {op} {val}"

    return query + ";"


# COUNT
def _build_count(tables, where_clause):
    query = "SELECT COUNT(*) " + f" FROM {tables[0]}"

    if where_clause:
        table, col, op, val = where_clause

        if isinstance(val, str) and not val.isdigit():
            val = f"'{val}'"

        query += f" WHERE {table}.{col} {op} {val}"

    return query + ";"


# GROUP BY
def _build_group_by(tables, columns, joins, aggregate, group_by):
    if not aggregate or not group_by:
        raise ValueError("GROUP_BY requires aggregate and group_by")

    group_table, group_col = group_by

    # SELECT
    select_part = f"{group_table}.{group_col}, {aggregate}(*)"
    query = f"SELECT {select_part}"

    # FROM
    base_table = tables[0]
    query += f" FROM {base_table}"

    # JOIN
    used_tables = {base_table}

    if joins:
        for left, right, left_col, right_col in joins:
            if left in used_tables and right not in used_tables:
                query += (
                    f" JOIN {right}"
                    f" ON {left}.{left_col} = {right}.{right_col} "
                )
                used_tables.add(right)

    query += f" GROUP BY {group_table}.{group_col}"

    return query + ";"


class QueryBuilder:
    def build(
            self,
            intent,
            tables,
            columns,
            joins,
            where_clause=None,
            aggregate=None,
            group_by=None,
    ):

        intent = intent.upper()

        if intent in {"SELECT", "SELECT_WHERE", "SELECT_JOIN"}:
            return _build_select(intent, tables, columns, joins, where_clause)

        elif intent == "COUNT":
            return _build_count(tables, where_clause)

        elif intent == "GROUP BY":
            return _build_group_by(tables, columns, joins, aggregate, group_by)

        else:
            raise ValueError(f"Unsupported intent {intent}")
