import argparse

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

def solve_homework():
    for instance_type in ["t2.micro", "t2.small", "t2.medium"]:
        response = create_default_instance(instance_type)
    last_id = response["Instances"][0]["InstanceId"]
    client.get_waiter("instance_running").wait(InstanceIds=[last_id])
    client.stop_instances(InstanceIds=[last_id])


def terminate_all_ec2():
    response = client.describe_instances()
    ids = []
    for res in response["Reservations"]:
        for instance in res["Instances"]:
            ids.append(instance["InstanceId"])
    client.terminate_instances(InstanceIds=ids)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--terminate", action="store_true")
    args = parser.parse_args()
    if args.terminate:
        terminate_all_ec2()
    else:
        solve_homework()