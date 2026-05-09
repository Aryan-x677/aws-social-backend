import { util } from '@aws-appsync/utils';

export function request(ctx) {

    return {
        operation: 'Query',

        query: {
            expression: 'userId = :userId',
            expressionValues: util.dynamodb.toMapValues({
                ':userId': ctx.args.userId
            })
        }
    };
}

export function response(ctx) {
    return ctx.result.items;
}