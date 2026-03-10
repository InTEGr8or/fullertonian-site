# Fullertonian Site Makefile

PROFILE := mark
INFRA_DIR := infra

.PHONY: deploy-cdk build deploy-site all request-cert

request-cert:
	python3 scripts/setup-ssl.py

deploy-cdk:
	cd $(INFRA_DIR) && npx cdk deploy --profile $(PROFILE)

build:
	npm run build

# We will implement this once we have the S3 bucket name from CDK outputs
deploy-site: build
	aws s3 sync dist/ s3://$(shell aws cloudformation describe-stacks --stack-name InfraStack --query "Stacks[0].Outputs[?OutputKey=='SiteBucketName'].OutputValue" --output text --profile $(PROFILE)) --profile $(PROFILE)

cdk-outputs:
	cd $(INFRA_DIR) && npx cdk list --outputs --profile $(PROFILE)

deploy: deploy-cdk deploy-site
