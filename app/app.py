from flask import Flask, render_template
from datetime import datetime, timedelta
import json
import boto3
app = Flask(_name_)
# AWS configuration - Replace with your actual values
region = 'ap-south-1'  # Replace with your AWS region
log_group_name = 'EC2SecurityLogs'  # Matches your CloudWatch log group
instance_id = 'i-0a512312baae0dbed-secure'  # Corrected instance ID (confirm in EC2 console)
metric_namespace = 'EC2SecurityMonitoring'  # Replace with your metric namespace
metric_name = 'FailedSSHAttempts'  # Replace with your metric name
alarm_name = 'FailedSSHKeyAlarm'  # Replace with your alarm name, or leave as fallback

# Initialize AWS clients
cloudwatch = boto3.client('cloudwatch', region_name=region)
cloudwatch_logs = boto3.client('logs', region_name=region)

@app.route('/')
def index():
    # Fetch failed SSH attempts (last hour)
    failed_logs = [{'timestamp': 'N/A', 'message': 'No failed SSH attempts found'}]
    try:
        start_time = int((datetime.utcnow() - timedelta(hours=1)).timestamp() * 1000)
        end_time = int(datetime.utcnow().timestamp() * 1000)
        print(f"Querying failed logs from {datetime.utcfromtimestamp(start_time / 1000)} to {datetime.utcfromtimestamp(end_time / 1000)}")
        log_response = cloudwatch_logs.filter_log_events(
            logGroupName=log_group_name,
            logStreamNames=[instance_id],
            filterPattern='"[preauth]"',  # Specific to failed attempts
            startTime=start_time,
            endTime=end_time,
            limit=10
        )
        events = log_response.get('events', [])
        print(f"Raw failed log response: {log_response}")
        if events:
            failed_logs = [
                {
                    'timestamp': datetime.utcfromtimestamp(event['timestamp'] / 1000).strftime('%Y-%m-%d %H:%M:%S'),
                    'message': event['message']
                }
                for event in events
            ]
        print(f"Processed failed logs: {failed_logs}")
    except Exception as e:
        print(f"Failed logs error: {e}")
        # Fallback without logStreamNames
        try:
            log_response = cloudwatch_logs.filter_log_events(
                logGroupName=log_group_name,
                filterPattern='"[preauth]"',
                startTime=start_time,
                endTime=end_time,
                limit=10
            )
            events = log_response.get('events', [])
            if events:
                failed_logs = [
                    {
                        'timestamp': datetime.utcfromtimestamp(event['timestamp'] / 1000).strftime('%Y-%m-%d %H:%M:%S'),
                        'message': event['message']
                    }
                    for event in events
                ]
            print(f"Fallback processed failed logs: {failed_logs}")
        except Exception as e2:
            print(f"Fallback failed logs error: {e2}")

    # Fetch all recent logs (last hour)
    logs = [{'timestamp': 'N/A', 'message': 'No logs found'}]
    try:
        print(f"Querying all logs from {datetime.utcfromtimestamp(start_time / 1000)} to {datetime.utcfromtimestamp(end_time / 1000)}")
        log_response = cloudwatch_logs.filter_log_events(
            logGroupName=log_group_name,
            logStreamNames=[instance_id],
            startTime=start_time,
            endTime=end_time,
            limit=20  # Increased limit for more logs
        )
        events = log_response.get('events', [])
        print(f"Raw all log response: {log_response}")
        if events:
            logs = [
                {
                    'timestamp': datetime.utcfromtimestamp(event['timestamp'] / 1000).strftime('%Y-%m-%d %H:%M:%S'),
                    'message': event['message']
                }
                for event in events
            ]
        print(f"Processed all logs: {logs}")
    except Exception as e:
        print(f"All logs error: {e}")
        # Fallback without logStreamNames
        try:
            log_response = cloudwatch_logs.filter_log_events(
                logGroupName=log_group_name,
                startTime=start_time,
                endTime=end_time,
                limit=20
            )
            events = log_response.get('events', [])
            if events:
                logs = [
                    {
                        'timestamp': datetime.utcfromtimestamp(event['timestamp'] / 1000).strftime('%Y-%m-%d %H:%M:%S'),
                        'message': event['message']
                    }
                    for event in events
                ]
            print(f"Fallback processed all logs: {logs}")
        except Exception as e2:
            print(f"Fallback all logs error: {e2}")

    # Fetch metric data (last 1 hour)
    timestamps = ['N/A']
    values = []
    try:
        end_time = datetime.utcnow()
        start_time = end_time - timedelta(hours=1)
        metric_response = cloudwatch.get_metric_data(
            MetricDataQueries=[
                {
                    'Id': 'failedSSH',
                    'MetricStat': {
                        'Metric': {
                            'Namespace': metric_namespace,
                            'MetricName': metric_name
                        },
                        'Period': 300,  # 5 minutes
                        'Stat': 'Sum'
                    }
                }
            ],
            StartTime=start_time,
            EndTime=end_time
        )
        timestamps = [t.strftime('%Y-%m-%d %H:%M:%S') for t in metric_response['MetricDataResults'][0]['Timestamps']]
        values = metric_response['MetricDataResults'][0]['Values']
        print(f"Metric response: Timestamps {timestamps}, Values {values}")
    except Exception as e:
        print(f"Metrics error: {e}")

    # Fetch alarm status
    alarm_status = 'UNKNOWN'
    try:
        alarm_response = cloudwatch.describe_alarms(AlarmNames=[alarm_name])
        if alarm_response.get('MetricAlarms'):
            alarm_status = alarm_response['MetricAlarms'][0]['StateValue']
        print(f"Alarm response: {alarm_response}")
    except Exception as e:
        print(f"Alarm error: {e}")

    return render_template(
        'dashboard.html',
        logs=logs,
        failed_logs=failed_logs,  # New variable for failed attempts
        metric_data=json.dumps({'labels': timestamps, 'values': values}),
        alarm_status=alarm_status
    )
if _name_ == '_main_':
    app.run(host='0.0.0.0', port=5001, debug=True)
