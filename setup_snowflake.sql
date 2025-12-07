-- 1. Setup Environment (Run as Admin)
USE ROLE ACCOUNTADMIN;

-- Create Database & Schema
CREATE DATABASE IF NOT EXISTS guardian_db;
CREATE SCHEMA IF NOT EXISTS guardian_db.public;

-- Create Image Repository
CREATE IMAGE REPOSITORY IF NOT EXISTS guardian_db.public.images;

-- Create Compute Pool (The VMs)
CREATE COMPUTE POOL IF NOT EXISTS guardian_pool
  MIN_NODES = 1
  MAX_NODES = 1
  INSTANCE_FAMILY = CPU_X64_S;

-- 2. Setup Permissions
CREATE ROLE IF NOT EXISTS guardian_role;
GRANT ROLE guardian_role TO ROLE ACCOUNTADMIN;

-- Grant Access
GRANT USAGE ON DATABASE guardian_db TO ROLE guardian_role;
GRANT USAGE ON SCHEMA guardian_db.public TO ROLE guardian_role;
GRANT READ, WRITE ON IMAGE REPOSITORY guardian_db.public.images TO ROLE guardian_role;
GRANT CREATE SERVICE ON SCHEMA guardian_db.public TO ROLE guardian_role; -- Missing permission!
GRANT USAGE, MONITOR ON COMPUTE POOL guardian_pool TO ROLE guardian_role;
GRANT BIND SERVICE ENDPOINT ON ACCOUNT TO ROLE guardian_role; -- Critical for public URLs

-- 3. Verify
USE ROLE guardian_role;
SHOW IMAGE REPOSITORIES IN SCHEMA guardian_db.public;
