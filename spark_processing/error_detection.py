from pyspark.sql.functions import col

def detect_errors(df):
    from pyspark.sql.functions import col
    errors = df.filter(col("status").isNull())
    return errors