class WhereClauseBuilder:
    def build(self, tokens, table):
        operators = {">", "<", ">=", "<=", "=", "!="}

        for i, token in enumerate(tokens):
            if token in operators:
                column = tokens[i - 1]
                operator = token
                value = tokens[i + 1]

                # convert numeric values
                if value.isdigit():
                    value = int(value)

                return table, column, operator, value

        return None
