# Task: Finalize Infrastructure, SSL, and Custom Domain

## Objective
Finalize the CDK stack to use the issued SSL certificate and the custom domain `thefullertonian.com`.

## Infrastructure Data (CRITICAL)
- **SSL Certificate ARN**: `arn:aws:acm:us-east-1:318364255844:certificate/16a7e886-b280-4167-8217-2fa2f1cfa755`
- **Status**: ISSUED (Verified via `dig` and `aws acm`).
- **Domain Names**: `thefullertonian.com`, `www.thefullertonian.com`
- **CloudFront Alias**: `d2hw28380i40hn.cloudfront.net` (Already configured in Namecheap).

## Requirements
1. **Update CDK Stack**: Ensure `infra/lib/infra-stack.ts` is updated to include the `domainNames` and `certificate` in the `cloudfront.Distribution` construct.
    - *Note*: A draft of this change was started, but it must be verified and deployed.
2. **Deploy**: Run `make deploy-cdk` to push the SSL/Domain changes to AWS.
3. **Verify**: Ensure the site is reachable via `https://thefullertonian.com`.
4. **Site Deployment**: Once the Landing Page UI is ready, run `make deploy-site` to sync the `dist/` folder to the S3 bucket.

## Commands
- `make deploy-cdk` (Requires `direnv` or `--profile mark`)
- `make deploy-site` (Requires `direnv` or `--profile mark`)

---
**Completed in commit:** `unknown`
