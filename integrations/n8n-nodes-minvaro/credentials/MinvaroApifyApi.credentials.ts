import type { IAuthenticateGeneric, ICredentialTestRequest, ICredentialType, INodeProperties } from 'n8n-workflow';

export class MinvaroApifyApi implements ICredentialType {
	name = 'minvaroApifyApi';
	displayName = 'Minvaro (Apify API token)';
	documentationUrl = 'https://docs.apify.com/account/api-tokens/limited-permissions';
	properties: INodeProperties[] = [
		{
			displayName: 'Apify API Token',
			name: 'apiToken',
			type: 'string',
			typeOptions: { password: true },
			default: '',
			description:
				'Your own Apify token. Runs are billed to your Apify account at each Minvaro tool price. A scoped token with Run on the minvaro Actors is enough.',
		},
	];
	authenticate: IAuthenticateGeneric = {
		type: 'generic',
		properties: { headers: { Authorization: '=Bearer {{$credentials.apiToken}}' } },
	};
	test: ICredentialTestRequest = {
		request: { baseURL: 'https://api.apify.com/v2', url: '/users/me' },
	};
}
