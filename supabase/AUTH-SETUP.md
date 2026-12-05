# Turning on login-only access (one-time setup)

Do these in order. Until step 3 is done, the deployed site will show the login
screen but data policies are still open — so don't push index.html before
running auth.sql, or do both together.

## 1. Set your own password first
You currently sign in by magic link, so your account has no password.
On the current live site, sign in once via magic link, then after the new
version is deployed use "Forgotten your password?" on the login screen —
OR simpler: in Supabase → Authentication → Users → your user → "Send password
recovery". Open the link, set a password.

## 2. Supabase Dashboard settings
Authentication → Sign In / Up → Email provider:
- "Confirm email" → OFF  (admin-created users can sign in immediately)
- "Allow new users to sign up" → leave ON (the Users screen needs it;
  strangers who self-signup get NO access — they have no profile row and
  see only the "awaiting approval" screen, and every table blocks them).

Storage → geo bucket → make it **private** (toggle off "Public bucket").

## 3. Run auth.sql
SQL Editor → paste all of supabase/auth.sql → Run.
This creates profiles/roles, locks every table to logged-in approved users
(writes admin-only), and seeds dupreez1979@gmail.com as Admin.

## 4. Push index.html (the new build)

## How it works day-to-day
- ☰ menu (top right): Profile · Users (admins only) · Log out.
- Users: add a person with email + temporary password + role
  (Viewer = read-only, Admin = full editing), optionally forcing a
  password change on first login. Revoke (✕) removes their access instantly.
- Password resets: ✉ button per user sends them a reset email.
- Viewers see everything (map, tours, reports) but no edit controls;
  the database itself also refuses their writes (RLS), so it's not
  just cosmetic.
