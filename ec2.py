import boto3
from dotenv import load_dotenv

load_dotenv()

def get_ec2_instances(ec2) -> list[dict]:
    response = ec2.describe_instances()
    instances = []
    for res in response["Reservations"]:
        for instance in res["Instances"]:
            instances.append(instance)
    return instances

def start_instances(ec2, ids: list[str]):
    response = ec2.start_instances(InstanceIds=ids)
    print(response)

def stop_instances(ec2, ids: list[str]):
    response = ec2.stop_instances(InstanceIds=ids)
    print(response)

def is_instance_running(instance: dict) -> bool:
    return instance["State"]["Name"] == "running"

def get_running_instances(instances: list[dict]) -> dict:
    result = {
        "total": len(instances),
        "running": 0
    }
    # running = filter(is_instance_running, instances)
    # result["running"] = len(list(running))
    for instance in instances:
        if instance["State"]["Name"] == "running":
            result["running"] += 1
            # result["running"] = result["running"] + 1
    return result

if __name__ == "__main__":
    ec2 = boto3.client("ec2")
    
    # Example - use resources instead of the low level client
    # ec2 = boto3.resource("ec2")
    # instances = ec2.instances.all()
    # for instance in instances:
    #     print(instance.state)

    instances = get_ec2_instances(ec2)
    result = get_running_instances(instances)
    print(result)

    stop_instances(ec2, ["i-06d82e42d46fed971"])
    start_instances(ec2, ["i-0c5800ab649371e2c"])

    result = get_running_instances(instances)
    print(result)