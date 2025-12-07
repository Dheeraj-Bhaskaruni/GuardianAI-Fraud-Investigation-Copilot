-- ============================================================================
-- SCRIPT: Create Guest User for Demo Access
-- PURPOSE: Create a restricted user that can ONLY access the GuardianAI Service.
-- ROLE REQUIRED: ACCOUNTADMIN (or SECURITYADMIN)
-- ============================================================================

USE ROLE ACCOUNTADMIN;

-- 1. Create a Restricted Role
CREATE OR REPLACE ROLE guardian_guest_role;

-- 2. Grant Usage Permissions (The "Path" to the Service)
GRANT USAGE ON DATABASE guardian_db TO ROLE guardian_guest_role;
GRANT USAGE ON SCHEMA guardian_db.public TO ROLE guardian_guest_role;
GRANT USAGE ON SERVICE guardian_db.public.guardian_service TO ROLE guardian_guest_role;

-- NOTE: We do NOT grant ownership or modification rights. Just USAGE.

-- 3. Create the Guest User
-- REPLACE 'ChangeMe123!' with a password of your choice.
CREATE OR REPLACE USER guest_user
  PASSWORD = 'ChangeMe123!'
  DEFAULT_ROLE = guardian_guest_role
  DEFAULT_WAREHOUSE = compute_wh
  MUST_CHANGE_PASSWORD = FALSE;

-- 4. Assign Role to User
GRANT ROLE guardian_guest_role TO USER guest_user;

-- ============================================================================
-- INSTRUCTIONS:
-- 1. Run this script.
-- 2. Give your friend the URL to the Dashboard.
-- 3. Give them the credentials:
--    Username: guest_user
--    Password: ChangeMe123! (or whatever you set above)
-- ============================================================================
