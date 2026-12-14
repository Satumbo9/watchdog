import boto3
import os 
from dotenv import load_dotenv 



# Loading env variables
load_dotenv()






try: 
    try:
        s3_client = boto3.client(
        "s3",
        endpoint_url=os.getenv("ENDPOINT_URL"),
        aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
        aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"))
        
    except Exception as e: 
        print(f"Unable to log to the bucket, {e}")

    response = s3_client.list_buckets()
    print("Connected to the s3 bucket")

    # Improved code must be written
    # for bucket in response['Bickets']:
    #     print(f"- {bucket['Name']}")


except Exception as e:
    print("Error connecting to Bucket")