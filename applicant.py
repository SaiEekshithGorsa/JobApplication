import json
import boto3

dynamodb = boto3.resource('dynamodb')

def lambda_handler(event, context):
    table_name = 'JobApplications'  # Replace with your table name
    table = dynamodb.Table(table_name)
    
    response = table.scan()
    applications = response.get('Items', [])
    

    
    return {
        'statusCode': 200,
        'headers': {'Content-Type': 'application/json'},
        'body': json.dumps({'applications': applications})
    }
