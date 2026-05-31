from dagster import job, op
import subprocess

@op
def ingest():
    subprocess.run(["python", "pipeline/ingest.py"], check=True)

@op
def validate():
    subprocess.run(["python", "pipeline/validate.py"], check=True)

@op
def transform():
    subprocess.run(["dbt", "run", "--profiles-dir", "."], cwd="dbt_pipeline", check=True)

@op
def test_data():
    subprocess.run(["dbt", "test", "--profiles-dir", "."], cwd="dbt_pipeline", check=True)

@job
def ventes_pipeline():
    test_data(transform(validate(ingest())))
