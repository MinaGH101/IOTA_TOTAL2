-- sql/fix_admin_data.sql
-- Run once after applying the code patch.
-- This fixes existing bad JSON data and makes sure old admin@example.com is renamed.

UPDATE users
SET email = 'admin@iota.com', is_active = TRUE
WHERE email = 'admin@example.com'
  AND NOT EXISTS (SELECT 1 FROM users WHERE email = 'admin@iota.com');

UPDATE iota_projects
SET content_blocks = '[]'::jsonb
WHERE content_blocks IS NULL
   OR content_blocks::jsonb = '{}'::jsonb;

-- If the previous query fails because content_blocks is JSON, not JSONB, use this instead:
-- UPDATE iota_projects
-- SET content_blocks = '[]'::json
-- WHERE content_blocks IS NULL
--    OR content_blocks::jsonb = '{}'::jsonb;

SELECT u.email, u.is_active, r.name, r.slug
FROM users u
JOIN user_roles ur ON ur.user_id = u.id
JOIN roles r ON r.id = ur.role_id
WHERE u.email = 'admin@iota.com';
