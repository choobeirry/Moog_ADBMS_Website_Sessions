import duckdb

duckdb.sql("""
COPY (
SELECT *
FROM read_csv_auto("website_sessions.csv")
)
TO 'output.parquet')
(FORMAT PARQUET);
""")

)
TO 'output.parquet')
(FORMAT PARQUET);
""")
