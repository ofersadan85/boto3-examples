import boto3  # pip install boto3
from dotenv import load_dotenv  # pip install python-dotenv

load_dotenv()
client = boto3.client("ec2", region_name="us-east-1")

# We need 3 computers (instances) - t2.micro, t2.small and t2.medium
# The t2.medium is expensive, so we want it shut down! The rest should be running

def create_default_instance(instance_type: str):
    return client.run_instances(
        ImageId='ami-0c1fe732b5494dc14',
        InstanceType=instance_type,
        MinCount=1,
        MaxCount=1,
        SubnetId="subnet-0b5feb7c658f78c53"
    )

if __name__ == "__main__":
    for instance_type in ["t2.micro", "t2.small", "t2.medium"]:
        response = create_default_instance(instance_type)

    last_id = response["Instances"][0]["InstanceId"]
    client.get_waiter("instance_running").wait(InstanceIds=[last_id])
    client.stop_instances(InstanceIds=[last_id])
