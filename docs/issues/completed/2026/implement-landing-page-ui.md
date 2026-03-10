# Task: Implement Value-First Astro Landing Page

## Objective
Build a high-performance, mobile-responsive landing page using Astro that implements the "Value-First" campaign strategy.

## Context
- **Environment**: Use `direnv` and `mise` for automatic environment and tool management.
- **Infrastructure**: A CDK stack already exists in the `infra/` directory.
- **Commands**: Use `make deploy-cdk` to update infra and `make deploy-site`.
- **AWS Profile**: Always use the `--profile mark` flag for AWS CLI or CDK commands (unless managed by direnv).
- **Endpoint**: POST form data to `https://eakb6ztuazr7qz2zqxma6ineqa0czrkl.lambda-url.us-east-1.on.aws/`.

## Requirements
- **UI/UX**: Use Vanilla CSS (Mandate). Focus on a clean, "Fullerton Life" aesthetic.
- **Form**: Capture `name` and `email`. Ensure basic frontend validation.
- **Content**: Use the following "Value-First" copy:
    - **Headline**: "Discover the Best of Fullerton"
    - **Subheadline**: "A weekly curated guide to hidden gems, local events, and the community resources that make our city a great place to live."
    - **Bullet Points**: 
        - ✅ Weekly guides to local events and restaurant openings.
        - ✅ Hidden public resources: pools, bike trails, and library secrets.
        - ✅ Supporting local: The best Fullerton shops and service providers.
- **Policy**: No mentions of politics or crime. Focus exclusively on positive community value.

## Implementation Steps
1. Create the layout and index page in `src/pages/index.astro`.
2. Implement the `fetch` POST logic to the Lambda endpoint.
3. Verify the form submission results in a successful "Lead captured" message.

---
**Completed in commit:** `unknown`
