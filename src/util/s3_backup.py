import os 
import boto3 
from dotenv import load_dotenv

#Load env variables 
load_dotenv()

#Biulding connection with the S3 Bucket 
s3_client = boto3.client(
    "s3",
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name=os.getenv("REGION")
)


#Checking if the connection works 
def check_connection():
    """This function check the connection with the S3 bucket and gives us a feedback """
     
    try: 
        response = s3_client.list_buckets()
    except Exception as e: 
        print(f"Something went wrong to connect the S3: {e}")
        return False

    print("Connected to AWS S3")
    for bucket in response["Buckets"]:
        print(f"- {bucket['Name']}")
    return True 


#Uploading the byte file to the S3 and can be checked later 

def upload_bytes(data, key, content_type="application/octet-stream", bucket=None):

    """Sents bytes to the S3 and gives back the URI object"""
    bucket = bucket or os.environ["BUCKET"]
    s3_client.put_object(Bucket=bucket, Key=key, Body=data, ContentType=content_type)
    return f"s3://{bucket}/{key}"



#Running/Testing the code locally
if __name__ == "__main__":  
    print("Testing the S3 connection ---> Main Function")
    check_connection()