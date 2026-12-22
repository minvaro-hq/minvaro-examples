import type { INodeType, INodeTypeDescription } from 'n8n-workflow';

const list = (param: string) =>
	`={{ $parameter["${param}"].split(",").map(s => s.trim()).filter(s => s) }}`;

export class Minvaro implements INodeType {
	description: INodeTypeDescription = {
		displayName: 'Minvaro',
		name: 'minvaro',
		icon: 'file:minvaro.svg',
		group: ['transform'],
		version: 1,
		subtitle: '={{ $parameter["operation"] }}',
		description: 'Open jobs from company ATS boards, company hiring signals and domain availability (runs on your Apify account)',
		defaults: { name: 'Minvaro' },
		inputs: ['main'],
		outputs: ['main'],
		credentials: [{ name: 'minvaroApifyApi', required: true }],
		requestDefaults: {
			baseURL: 'https://api.apify.com/v2',
			headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
			qs: { format: 'json', clean: true, timeout: 280 },
		},
		properties: [
			{
				displayName: 'Operation',
				name: 'operation',
				type: 'options',
				noDataExpression: true,
				default: 'hiringSignals',
				options: [
					{
						name: 'Get Company Hiring Signals',
						value: 'hiringSignals',
						action: 'Get company hiring signals',
						description: 'Open jobs, new jobs in 7 and 30 days, momentum score, top functions per company website',
						routing: {
							request: {
								method: 'POST',
								url: '/acts/minvaro~company-hiring-signals/run-sync-get-dataset-items',
								qs: { maxTotalChargeUsd: '={{ $parameter["maxTotalChargeUsd"] }}' },
								body: {
									companies: list('companies'),
									signalKeywords: list('signalKeywords'),
								},
							},
						},
					},
					{
						name: 'Get Open Jobs (ATS)',
						value: 'atsJobs',
						action: 'Get open jobs from company ATS boards',
						description: 'Every open job from Greenhouse, Lever, Ashby, Workable, Recruitee and SmartRecruiters boards',
						routing: {
							request: {
								method: 'POST',
								url: '/acts/minvaro~ats-jobs-radar/run-sync-get-dataset-items',
								qs: { maxTotalChargeUsd: '={{ $parameter["maxTotalChargeUsd"] }}' },
								body: {
									companies: list('companies'),
									keywords: list('keywords'),
									postedWithinDays: '={{ $parameter["postedWithinDays"] }}',
									onlyNewJobs: '={{ $parameter["onlyNewJobs"] }}',
									includeDescription: false,
									maxResults: '={{ $parameter["maxResults"] }}',
								},
							},
						},
					},
					{
						name: 'Check Domain Availability',
						value: 'domains',
						action: 'Check domain availability',
						description: 'Bulk availability via registry RDAP with DNS fallback',
						routing: {
							request: {
								method: 'POST',
								url: '/acts/minvaro~brand-name-domain-finder/run-sync-get-dataset-items',
								qs: { maxTotalChargeUsd: '={{ $parameter["maxTotalChargeUsd"] }}' },
								body: {
									names: list('names'),
									tlds: list('tlds'),
									maxGeneratedNames: 0,
								},
							},
						},
					},
				],
			},
			{
				displayName: 'Companies',
				name: 'companies',
				type: 'string',
				default: '',
				required: true,
				placeholder: 'figma.com, notion.so, jobs.ashbyhq.com/ramp',
				description: 'Comma-separated company websites, ATS slugs or board URLs',
				displayOptions: { show: { operation: ['hiringSignals', 'atsJobs'] } },
			},
			{
				displayName: 'Signal Keywords',
				name: 'signalKeywords',
				type: 'string',
				default: '',
				placeholder: 'security, data',
				description: 'Comma-separated keywords counted in job titles (optional)',
				displayOptions: { show: { operation: ['hiringSignals'] } },
			},
			{
				displayName: 'Keywords',
				name: 'keywords',
				type: 'string',
				default: '',
				placeholder: 'engineer, sales',
				description: 'Comma-separated title keywords (optional)',
				displayOptions: { show: { operation: ['atsJobs'] } },
			},
			{
				displayName: 'Posted Within Days',
				name: 'postedWithinDays',
				type: 'number',
				default: 0,
				description: '0 means any date',
				displayOptions: { show: { operation: ['atsJobs'] } },
			},
			{
				displayName: 'Only New Jobs Since Last Run',
				name: 'onlyNewJobs',
				type: 'boolean',
				default: false,
				displayOptions: { show: { operation: ['atsJobs'] } },
			},
			{
				displayName: 'Max Results',
				name: 'maxResults',
				type: 'number',
				default: 200,
				description: '0 means no limit',
				displayOptions: { show: { operation: ['atsJobs'] } },
			},
			{
				displayName: 'Names',
				name: 'names',
				type: 'string',
				default: '',
				required: true,
				placeholder: 'minvaro, datamine',
				description: 'Comma-separated names to check',
				displayOptions: { show: { operation: ['domains'] } },
			},
			{
				displayName: 'TLDs',
				name: 'tlds',
				type: 'string',
				default: 'com, io, ai',
				displayOptions: { show: { operation: ['domains'] } },
			},
			{
				displayName: 'Max Charge per Run (USD)',
				name: 'maxTotalChargeUsd',
				type: 'number',
				typeOptions: { numberPrecision: 2 },
				default: 0.5,
				description: 'Hard spend cap passed to Apify as maxTotalChargeUsd',
			},
		],
	};
}
