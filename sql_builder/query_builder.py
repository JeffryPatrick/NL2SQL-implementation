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

        # AGGREGATE

        if aggregate:
            if columns:
                select_part = f"{aggregate}({columns[0]})"
            else:
                select_part = f"{aggregate}(*)"
        else:
            if columns:
                select_part = ", ".join(columns)
            else:
                select_part = "*"

        query = f"SELECT {select_part}"

        # FROM CLAUSE

        base_table = tables[0]
        query += f" FROM {base_table}"

        # JOIN CLAUSE (ONLY WHEN NEEDED)

        used_tables = set(tables)

        if len(tables) > 1 and joins:
            for left, right, left_col, right_col in joins:
                if left in used_tables and right in used_tables:
                    query += (
                        f"JOIN {right}"
                        f" ON {left}.{left_col} = {right}.{right_col} "
                    )

        if where_clause:
            col, op, val = where_clause

            if isinstance(val, str) and not val.isdigit():
                val = f"'{val}'"

            query += f" WHERE {col} {op} {val}"

        table, col = group_by
        if table and col:
            query += f" GROUP BY {table}.{col}"

        return query + ";"
