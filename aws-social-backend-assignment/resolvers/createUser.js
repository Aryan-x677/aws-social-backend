import { util } from '@aws-appsync/utils';

export function request(ctx) {
    const id = util.autoId();

    return {
        operation: 'PutItem',

        key: util.dynamodb.toMapValues({
            userId: id
        }),

        attributeValues: util.dynamodb.toMapValues({
            email: ctx.args.email,
            username: ctx.args.username,
            createdAt: util.time.nowISO8601()
        })
    };
}

export function response(ctx) {
    return ctx.result;
}