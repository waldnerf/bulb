#!/usr/bin/env bash
# Runs the row-level security tests on a scratch Postgres database (needs a local server and a role that can create databases).
set -euo pipefail
cd "$(dirname "$0")/../.."
DB=${DB:-bulb_rls_test}
psql -q -d postgres -c "drop database if exists $DB" -c "create database $DB"
psql -v ON_ERROR_STOP=1 -q -d "$DB" -f supabase/tests/rls.sql 2>&1 | grep -E "PASS|FAIL|ERROR" | sed 's/^psql:[^ ]* NOTICE:  //'
psql -q -d postgres -c "drop database $DB"
