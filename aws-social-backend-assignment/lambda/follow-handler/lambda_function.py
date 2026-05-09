import json
import boto3
import os
from datetime import datetime

dynamodb = boto3.resource('dynamodb')
sqs = boto3.client('sqs')

follows_table = dynamodb.Table('Follows')

QUEUE_URL = os.getenv('SQS_QUEUE_URL')

def lambda_handler(event, context):

    arguments = event['arguments']

    user_id = event['identity']['sub']
    target_user_id = arguments['targetUserId']

    follow_item = {
        'userId': user_id,
        'targetUserId': target_user_id,
        'status': 'pending',
        'createdAt': datetime.utcnow().isoformat()
    }

    follows_table.put_item(Item=follow_item)

    notification_event = {
        'type': 'FOLLOW_REQUEST',
        'targetUserId': target_user_id,
        'actorUserId': user_id,
        'message': 'You received a follow request'
    }

    sqs.send_message(
        QueueUrl=QUEUE_URL,
        MessageBody=json.dumps(notification_event)
    )

    return follow_item