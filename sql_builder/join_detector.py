class JoinDetector:
    def detect(self, used_tables, loader):
        joins = []
        if len(used_tables) <= 1:
            return joins  # NO JOIN

        for table in used_tables:
            fks = loader.foreign_keys(table)
            for fk in fks:
                if fk["referred_table"] in used_tables:
                    joins.append(
                        (
                            table,
                            fk["referred_table"],
                            fk["constrained_columns"][0],
                            fk["referred_columns"][0],
                        )
                    )

        return joins
