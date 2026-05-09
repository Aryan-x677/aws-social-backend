# AWS Social Backend Assignment

A scalable serverless social backend built using AWS AppSync, Amazon Cognito, DynamoDB, Lambda, and SQS.

This project implements:
- User authentication
- Follow request system
- Followers/followings queries
- Realtime GraphQL subscriptions
- Asynchronous notification processing
- Event-driven backend architecture

---

# Tech Stack

- AWS AppSync
- Amazon Cognito
- AWS Lambda
- Amazon DynamoDB
- Amazon SQS
- GraphQL
- Python
- AppSync JavaScript Resolvers

---

# Features

## Authentication
- User authentication using Amazon Cognito User Pools
- Protected GraphQL operations using Cognito authorization

---

## User System
- Create users
- Retrieve user information

---

## Follow System
- Send follow requests
- Accept follow requests
- Retrieve followers
- Retrieve followings

---

## Realtime Features
- Realtime follow acceptance subscription
- Realtime notifications subscription

---

## Notification System
- Notifications processed asynchronously
- SQS queue for decoupled event processing
- Lambda consumer stores notifications in DynamoDB

---

# Architecture

```text
Client
   ↓
AWS AppSync (GraphQL API)
   ↓
Lambda Resolvers
   ↓
DynamoDB

Realtime Updates:
AWS AppSync Subscriptions

Async Notification Flow:
Mutation
   ↓
SQS Queue
   ↓
Notification Consumer Lambda
   ↓
Notifications Table
```

---

# DynamoDB Tables

## Users

Stores user profile information.

### Fields
- userId
- email
- username
- createdAt

---

## Follows

Stores follow relationships.

### Fields
- userId
- targetUserId
- status
- createdAt

### GSI

A Global Secondary Index was created on:

```text
targetUserId-index
```

This allows efficient reverse querying of followers.

---

## Notifications

Stores user notifications.

### Fields
- userId
- id
- type
- actorUserId
- message
- createdAt
- read

---

# GraphQL Schema Features

## Mutations
- createUser
- requestFollow
- acceptFollow
- createNotification

---

## Queries
- getUser
- getFollowers
- getFollowings

---

## Subscriptions
- onFollowAccepted
- onNotification

---

# Authentication & Authorization

Amazon Cognito User Pools are used as the primary authorization mechanism.

Protected GraphQL operations use:

```graphql
@aws_cognito_user_pools
```

Subscriptions are also protected using Cognito authorization.

---

# Notification Processing

Notifications are processed asynchronously using Amazon SQS and AWS Lambda.

This decouples notification creation from the main request flow and improves:
- scalability
- reliability
- fault tolerance

Flow:

```text
Mutation
   ↓
SQS Queue
   ↓
Notification Consumer Lambda
   ↓
Notifications Table
```

---

# Project Structure

```text
aws-social-backend-assignment/
│
├── README.md
├── schema.graphql
├── architecture.txt
├── infrastructure.md
├── .env.example
│
├── lambda/
│   ├── follow-handler/
│   └── notification-consumer/
│
├── resolvers/
│
└── amplify/
```

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <repository-url>
```

---

## 2. Configure AWS Services

Create:
- Cognito User Pool
- AppSync GraphQL API
- DynamoDB tables
- Lambda functions
- SQS queue

---

## 3. Configure DynamoDB Tables

### Users Table
Partition Key:

```text
userId
```

---

### Follows Table

Partition Key:

```text
userId
```

Sort Key:

```text
targetUserId
```

Create GSI:

```text
targetUserId-index
```

---

### Notifications Table

Partition Key:

```text
userId
```

Sort Key:

```text
id
```

---

## 4. Deploy Lambda Functions

Deploy:
- follow-handler
- notification-consumer

Add required environment variables.

Example:

```env
QUEUE_URL=your-sqs-queue-url
```

---

## 5. Configure AppSync

- Add schema
- Configure resolvers
- Configure Cognito authorization
- Configure subscriptions

---

# Key Architectural Decisions

## Why DynamoDB?

DynamoDB was chosen for:
- scalability
- serverless architecture
- low latency key-value access

---

## Why Use a GSI?

A Global Secondary Index on `targetUserId`
was used to efficiently query followers in reverse direction.

---

## Why SQS + Lambda?

Notifications are processed asynchronously using SQS and Lambda to decouple notification creation from mutations.

Benefits:
- scalability
- fault tolerance
- reliability

---

## Why AppSync Subscriptions?

AppSync subscriptions provide realtime updates for:
- follow acceptance
- notifications

---

# Trade-offs & Limitations

- Infrastructure was configured manually through AWS Console instead of fully automated IaC templates.
- Pagination was not implemented for queries.
- Notifications currently support basic event types only.
- Additional production-level security hardening can be added.

---

# Screenshots

Screenshots demonstrating:
- GraphQL operations
- Realtime subscriptions
- DynamoDB tables
- Notifications flow

are included in the `screenshots/` folder.

---

# Author

Aryan Sharma
