import json
import boto3
import uuid
from datetime import datetime

dynamodb = boto3.resource("dynamodb")

table = dynamodb.Table("Notifications")

def lambda_handler(event, context):

    for record in event["Records"]:

        body = json.loads(record["body"])

        if body['targetUserId'] is None:
            
            continue

        notification = {
            'userId': body['targetUserId'],
            'id': str(uuid.uuid4()),
            'type' : body['type'],
            'actorUserId' : body['actorUserId'],
            'message' : body['message'],
            'createdAt' : datetime.utcnow().isoformat(),
            'read' : False
        }

        table.put_item(Item=notification)

    
    return {
        'statusCode': 200,
        'body': json.dumps('Notifictations saved!')
    }
