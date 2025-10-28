import json
import boto3

def lambda_handler(event, context):
    s3 = boto3.client('s3')
    source_bucket = event['Records'][0]['s3']['bucket']['name']
    source_key = event['Records'][0]['s3']['object']['key']
    
    # Read the uploaded file
    response = s3.get_object(Bucket=source_bucket, Key=source_key)
    content = response['Body'].read().decode('utf-8')
    data = json.loads(content)

    # Example transformation: add a field
    data['processed'] = True
    transformed_content = json.dumps(data)

    # Write to processed bucket
    target_bucket = 'etl25-processed-bucket'
    target_key = f'processed/{source_key}'

    s3.put_object(
        Bucket=target_bucket,
        Key=target_key,
        Body=transformed_content.encode('utf-8'),
        ContentType='application/json'
    )

    return {
        'statusCode': 200,
        'body': f'Processed {source_key} and stored in {target_bucket}/{target_key}'
    }
