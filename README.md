# AWS Automated Cost Optimizer

## 📌 Project Overview
This project is a Python-based automation script designed to optimize AWS cloud costs. It automatically identifies and stops EC2 instances tagged as `Environment: Dev` that are running during non-business hours.

## ⚙️ Tech Stack
* **Cloud Provider:** AWS (Lambda, EventBridge, IAM)
* **Language:** Python 3.9 (Boto3 SDK)
* **Infrastructure:** Serverless

## 🔧 How It Works
1.  **Trigger:** An AWS EventBridge (Scheduler) rule triggers the Lambda function every day at 7:00 PM.
2.  **Filter:** The Python script scans the region for EC2 instances with the tag `Environment: Dev`.
3.  **Action:** It filters for instances that are currently `Running` and issues a `StopInstances` API call.
4.  **Result:** Prevents development servers from running idle overnight, reducing EC2 costs by approx. 60%.

## 🚀 How to Deploy
1.  Create an AWS Lambda function with Python 3.9 runtime.
2.  Paste the code from `scheduler.py`.
3.  Attach an IAM role with `ec2:StopInstances` and `ec2:DescribeInstances` permissions.
4.  Set up an EventBridge Schedule (Cron expression: `cron(0 19 * * ? *)`).