from ec2 import get_running_instances, get_ec2_instances

# pip install pytest

def test_get_running():
    instances = get_ec2_instances()
    result = get_running_instances(instances)
    assert result["total"] == 2
    assert result["running"] == 2