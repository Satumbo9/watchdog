import boto3
import os 
from dotenv import load_dotenv 

# Loading env variables
load_dotenv()

try: 

    s3_client = boto3.client(
    "s3",
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=os.getenv("REGION"),        
    )
        
  

    response = s3_client.list_buckets()
    print("Connected to the AWS S3")


    for bucket in response["Buckets"]:
        print(f"- {bucket['Name']}")

except Exception as e:
    print(f"Error connecting to Bucket, {e}")
