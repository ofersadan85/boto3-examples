import json
import boto3
from dotenv import load_dotenv
from argparse import ArgumentParser

# Homework
# Add pydantic (latest version) to requirements.txt
# Create Ec2Instance pydantic model (class) with all the fields we care about
# Replace (almost) all `print` with logging
# Logging must be both to a file and to stdout, both with different levels

load_dotenv()

def get_ec2_instances(ec2) -> list[dict]:
    if ec2 is None:
        with open("ec2.json") as f:
            response = json.load(f)
    else:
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

def print_all_instances(instances: list[dict]):
    for number, instance in enumerate(instances):
        instance_type = instance["InstanceType"]
        instance_id = instance["InstanceId"]
        state = instance["State"]["Name"].capitalize()
        entry = f"{number + 1}. {instance_type} ({instance_id}) - {state}"
        print(entry)

def flip_instance_state(instance: dict):
    if instance["State"]["Name"] == "running":
        print("Stopping instance")
    else:
        print("Starting instance")



if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--start", nargs="+")
    parser.add_argument("--stop", nargs="+")
    args = parser.parse_args()

    ec2 = boto3.client("ec2")

    # python ec2.py
    # List all the ec2 computer ids, type and their state
    # Example:
    # 1. t2.micro (i-06d82e42d46fed971) - Running
    # 2. t2.micro (i-0c5800ab649371e2c) - Stopped
    # Choose a machine to change state (from running to stopped, or from stopped to running): 1
    instances = get_ec2_instances(ec2)
    running = get_running_instances(instances)
    print(running)
    print_all_instances(instances)
    if not args.list:
        # python ec2.py --list
        # Only print the list of states, without waiting for user input, and exit
        while True:
            user_choice = input("Choose a machine to change state (running=>stopped, or stopped=>running): ")
            try:
                user_choice = int(user_choice)
                if user_choice > len(instances) or user_choice <= 0:
                    print("The number you selected out of range")
                else:
                    break
            except ValueError:
                print("Please enter only numbers")
        flip_instance_state(instances[user_choice - 1])

    # python ec2.py --start i-06d82e42d46fed971 i-0c5800ab649371e2c
    if args.start:
        start_instances(ec2, args.start)
    # python ec2.py --stop i-06d82e42d46fed971 i-0c5800ab649371e2c
    if args.stop:
        stop_instances(ec2, args.stop)
