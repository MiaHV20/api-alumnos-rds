import boto3
import pymysql
import os
import json

def lambda_handler(event, context):
    sm = boto3.client("secretsmanager")
    secret = json.loads(
        sm.get_secret_value(
            SecretId=os.environ["SECRET_NAME"]
        )["SecretString"]
    )

    connection = pymysql.connect(
        host=os.environ["DB_HOST"],
        user=secret["username"],
        password=secret["password"],
        db=os.environ["DB_NAME"],
        connect_timeout=5
    )

    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM alumnos")
            results = cursor.fetchall()

        return {
            "statusCode": 200,
            "body": json.dumps(results, default=str)
        }
    finally:
        connection.close()
