class TableMapper:
    def map_table(self, tokens, schema):

        detected_tables = set()

        # Direct table name match
        for token in tokens:
            if token in schema:
                detected_tables.add(token)

        # Column-based inference
        for token in tokens:
            for table, columns in schema.items():
                if token in columns:
                    detected_tables.add(table)

        # Fallback - choose dominant table
        if not detected_tables:
            detected_tables.add(list(schema.keys())[0])

        return list(detected_tables)
