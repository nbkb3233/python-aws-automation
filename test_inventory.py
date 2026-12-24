import unittest
from inventory import collect_instances

class FakePager:
    def paginate(self):
        return [
            {"Reservations": [{"Instances": [{
                "InstanceId": "i-demo", "InstanceType": "t3.micro",
                "State": {"Name": "running"}, "Tags": [{"Key": "Name", "Value": "demo"}]
            }]}]},
            {"Reservations": []}
        ]

class FakeEC2:
    def get_paginator(self, name):
        assert name == "describe_instances"
        return FakePager()

class TestInventory(unittest.TestCase):
    def test_inventory(self):
        self.assertEqual(collect_instances(FakeEC2()), [{
            "id": "i-demo", "name": "demo", "type": "t3.micro", "state": "running"
        }])
