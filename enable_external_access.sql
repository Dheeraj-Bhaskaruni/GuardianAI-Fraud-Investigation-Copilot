-- ============================================================================
-- SCRIPT: Enable External Access for OpenAI (TEMPLATE)
-- PURPOSE: Allow GuardianAI container to connect to api.openai.com
-- ROLE REQUIRED: ACCOUNTADMIN
-- ============================================================================

USE ROLE ACCOUNTADMIN;
USE DATABASE guardian_db;
USE SCHEMA public;

-- 1. Create Network Rule (Whitelist the URL)
CREATE OR REPLACE NETWORK RULE openai_network_rule
  MODE = EGRESS
  TYPE = HOST_PORT
  VALUE_LIST = ('api.openai.com');

-- 2. Create Secret (Store API Key securely)
-- REPLACE 'your-api-key-here' with your actual OpenAI API Key.
CREATE OR REPLACE SECRET openai_api_key
  TYPE = GENERIC_STRING
  SECRET_STRING = 'your-api-key-here';

-- 3. Create Integration (Link Rule + Secret)
CREATE OR REPLACE EXTERNAL ACCESS INTEGRATION openai_access_integration
  ALLOWED_NETWORK_RULES = (openai_network_rule)
  ALLOWED_AUTHENTICATION_SECRETS = (openai_api_key)
  ENABLED = TRUE;

-- 4. Grant Privileges to the Role
GRANT USAGE ON INTEGRATION openai_access_integration TO ROLE guardian_role;
GRANT READ ON SECRET openai_api_key TO ROLE guardian_role;
