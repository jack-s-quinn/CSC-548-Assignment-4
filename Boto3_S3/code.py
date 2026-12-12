"""
Amazon S3 with the Boto3 client
    Step 1  Connect to Amazon S3 with a Boto3 client
    Step 2  Try a bucket name that is already taken (shows the error)
    Step 3  Create a bucket with a unique name
    Step 4  Write a small text file on your computer
    Step 5  Upload the file to the bucket
    Step 6  Download the file under a new name and print it
    Step 7  Delete the file from the bucket
    Step 8  Try to download the deleted file (shows the 404 error)
"""

import uuid

import boto3
from botocore.exceptions import ClientError

# =============================================================================
#  YOUR AWS ACCESS KEY
#  Copy the two values from the .csv file you downloaded from IAM.
#  If you leave the placeholders, Boto3 looks for keys already saved on this
#  computer (for example by the AWS CLI command "aws configure").
#  NEVER share this file or upload it to GitHub once your real keys are in it.
# =============================================================================
AWS_ACCESS_KEY_ID = ""
AWS_SECRET_ACCESS_KEY = ""
# Keep us-east-2: our AWS accounts may create buckets only in this Region.
AWS_REGION = "us-east-2"
# =============================================================================

# Bucket names are shared by all AWS users, so we add 8 random characters.
BUCKET_NAME = "quinn-jack" + uuid.uuid4().hex[:8]


def main():
    print("Step 1: Connect to Amazon S3")
    if AWS_ACCESS_KEY_ID.startswith("YOUR_"):
        client = boto3.client("s3", region_name=AWS_REGION)
    else:
        client = boto3.client(
            "s3",
            aws_access_key_id=AWS_ACCESS_KEY_ID,
            aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
            region_name=AWS_REGION,
        )
    print("Client ready.")

    print("\nStep 2: Try a bucket name that is already taken")
    try:
        client.create_bucket(
            Bucket="my-first",
            CreateBucketConfiguration={"LocationConstraint": AWS_REGION})
    except client.exceptions.BucketAlreadyExists as error:
        print(error)

    print("\nStep 3: Create a bucket with a unique name")
    response = client.create_bucket(
        Bucket=BUCKET_NAME,
        CreateBucketConfiguration={"LocationConstraint": AWS_REGION})
    print("Bucket name:", BUCKET_NAME)
    print("HTTP status code:", response["ResponseMetadata"]["HTTPStatusCode"])
    print("Location:", response["Location"])
    input("Check the bucket in the AWS Console, then press Enter...")

    print("\nStep 4: Write a small text file")
    with open("quinn-jack.txt", "w") as file:
        file.write("This is AWS Boto3.")
    print("Wrote quinn-jack.txt")

    print("\nStep 5: Upload the file to the bucket")
    client.upload_file(Filename="quinn-jack.txt",
                       Bucket=BUCKET_NAME,
                       Key="test-upload-file")
    print("Uploaded quinn-jack.txt as test-upload-file")
    input("Check the bucket in the AWS Console, then press Enter...")

    print("\nStep 6: Download the file under a new name and print it")
    client.download_file(Bucket=BUCKET_NAME,
                         Key="test-upload-file",
                         Filename="quinn-jack.txt")
    with open("quinn-jack.txt", "r") as f:
        print(f.read())

    print("\nStep 7: Delete the file from the bucket")
    response = client.delete_object(Bucket=BUCKET_NAME,
                                    Key="test-upload-file")
    print("HTTP status code:", response["ResponseMetadata"]["HTTPStatusCode"])
    input("Check the bucket in the AWS Console, then press Enter...")

    print("\nStep 8: Try to download the deleted file")
    try:
        client.download_file(Bucket=BUCKET_NAME,
                             Key="test-upload-file",
                             Filename="quinn-jack.txt")
    except ClientError as error:
        print(error)

    print("\nDone. The empty bucket", BUCKET_NAME, "is still in your account.")


if __name__ == "__main__":
    main()
