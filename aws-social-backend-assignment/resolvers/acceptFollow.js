import { util } from '@aws-appsync/utils';

export function request(ctx) {

    const { userId, targetUserId } = ctx.args;

    return {
        operation: 'UpdateItem',

        key: util.dynamodb.toMapValues({
            userId,
            targetUserId
        }),

        update: {
            expression: 'SET #status = :status',
            expressionNames: {
                '#status': 'status'
            },
            expressionValues: util.dynamodb.toMapValues({
                ':status': 'accepted'
            })
        }
    };
}

export function response(ctx) {
    return {
        userId: ctx.args.userId,
        targetUserId: ctx.args.targetUserId,
        status: 'accepted',
        createdAt: util.time.nowISO8601()
    };
}