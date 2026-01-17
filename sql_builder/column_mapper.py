class ColumnMapper:
    def map_columns(self, tokens, schema, tables):
        table_columns = {}

        for table in tables:
            matched_cols = []

            for token in tokens:
                if token in schema.get(table, []):
                    matched_cols.append(token)

            if matched_cols:
                table_columns[table] = matched_cols

        return table_columns
