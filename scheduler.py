import boto3

# Define the region (Change this to your region, e.g., 'us-east-1')
region = 'us-east-1'
ec2 = boto3.client('ec2', region_name=region)

def lambda_handler(event, context):
    # Filter for instances that are RUNNING and have the tag 'Environment: Dev'
    filters = [
        {'Name': 'instance-state-name', 'Values': ['running']},
        {'Name': 'tag:Environment', 'Values': ['Dev']}
    ]
    
    # Find the instances
    instances = ec2.describe_instances(Filters=filters)
    RunningInstances = []
    
    for reservation in instances['Reservations']:
        for instance in reservation['Instances']:
            RunningInstances.append(instance['InstanceId'])
            
    # Stop the instances
    if len(RunningInstances) > 0:
        ec2.stop_instances(InstanceIds=RunningInstances)
        print(f"Stopped the following instances: {RunningInstances}")
    else:
        print("No running instances found with tag 'Environment: Dev'")