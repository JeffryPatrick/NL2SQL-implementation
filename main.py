# from utils.nltk_setup import ensure_nltk_resources
from preprocessing.text_preprocessor import TextPreprocessor
from preprocessing.nlp_processor import NLPProcessor
from schema.schema_loader import SchemaLoader
from ml.intent_classifier import IntentClassifier
from sql_builder import table_mapper, query_builder, column_mapper, where_clause, join_detector, aggregate_detection


# ensure_nltk_resources()

def get_table_from_columns(columns, schema):
    used_tables = set()
    for table, cols in schema.items():
        for col in cols:
            if col in columns:
                used_tables.add(table)

    return used_tables


query = "average of employees"

tp = TextPreprocessor()
np = NLPProcessor()
ic = IntentClassifier()

clean = tp.preprocess(query)
tokens = tp.lemmatize(tp.remove_stopwords(tp.tokenize(clean)))

print("Clean: ", clean)

print("Tokens: ", tokens)

intent = ic.predict(clean)
print("Predicted Intent: ", intent)

loader = SchemaLoader("mysql+pymysql://root:1234@localhost:3306/nl2sql_db")
schema = loader.load_schema()

print("Schema: ", schema)

table = table_mapper.TableMapper().map_table(tokens, schema)
print("Table: ", table)

columns = column_mapper.ColumnMapper().map_columns(tokens, schema, table)
print("Columns: ", columns)

used_tables = get_table_from_columns(columns, schema)

joins = join_detector.JoinDetector().detect(used_tables, loader)
print("Joins: ", joins)

where = where_clause.WhereClauseBuilder().build(tokens, table)
print("Where: ", where)

aggregate = aggregate_detection.detect_aggregate(tokens)
print("Aggregate: ", aggregate)

group_by = aggregate_detection.detect_group_by(tokens, schema)
print("GroupBy: ", group_by)

sql = query_builder.QueryBuilder().build(intent, table, columns, joins, where, aggregate, group_by)

print("SQL: ", sql)
