from pyspark.sql.functions import regexp_extract

def load_log_file(spark, file_path):
    df = spark.read.text(file_path)

    log_df = df.select(
        regexp_extract('value', r'(\d+\.\d+\.\d+\.\d+)', 1).alias('ip'),
        regexp_extract('value', r'\"(GET|POST|PUT|DELETE)', 1).alias('method'),
        regexp_extract('value', r'\"[A-Z]+ (.*?) HTTP', 1).alias('endpoint'),
        regexp_extract('value', r'HTTP/\d\.\d\" (\d+)', 1).alias('status'),
        regexp_extract('value', r'\s(\d+)$', 1).alias('size')
    )

    return log_df