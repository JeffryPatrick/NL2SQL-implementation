class WhereClauseBuilder:
    def build(self, tokens):
        if "where" not in tokens:
            return ""
        idx = tokens.index("where")
        return f"WHERE {tokens[idx + 1]} {tokens[idx + 2]} {tokens[idx + 3]}"
