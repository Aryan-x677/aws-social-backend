# Infrastructure Overview

This project uses AWS managed serverless services.

## Services Used

- AWS AppSync
- Amazon Cognito
- AWS Lambda
- Amazon DynamoDB
- Amazon SQS

---

# DynamoDB Tables

## Users

Partition Key:
- userId

---

## Follows

Partition Key:
- userId

Sort Key:
- targetUserId

Global Secondary Index:
- targetUserId-index

---

## Notifications

Partition Key:
- userId

Sort Key:
- id

---

# Lambda Functions

## follow-handler

Responsible for:
- creating follow requests
- publishing SQS notification events

---

## notification-consumer

Responsible for:
- consuming SQS events
- creating notification records

---

# Authentication

Amazon Cognito User Pools are used for GraphQL authorization.

---

# Realtime Features

Realtime updates implemented using AWS AppSync subscriptions.