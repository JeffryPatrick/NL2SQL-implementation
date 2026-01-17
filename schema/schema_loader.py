from sqlalchemy import create_engine, inspect


class SchemaLoader:
    def __init__(self, db_url):
        self.engine = create_engine(db_url)
        self.inspector = inspect(self.engine)

    def load_schema(self):
        schema = {}
        for table in self.inspector.get_table_names():
            schema[table] = [col["name"] for col in self.inspector.get_columns(table)]

        return schema

    def foreign_keys(self, table):
        return self.inspector.get_foreign_keys(table)