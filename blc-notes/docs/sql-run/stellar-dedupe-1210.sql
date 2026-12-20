-- Stellar Insulations: one client, not two (10 Dec).
-- Real one:  8fa1945b-23aa-4eb6-87af-e713d0590f5a (marketplace since March, jobs, logins, surveys)
-- Empty copy: a1ee82ba-6fa3-4332-ad44-31a6f143649d (made by the CRM on 30 Nov, nothing on it)
begin;

-- 1. The CRM deal points at the real Stellar, so the win and its money land on them.
update hub_crm_deals
   set company_id = '8fa1945b-23aa-4eb6-87af-e713d0590f5a', outcome = 'linked', linked_on = 'manual',
       held = false, client_name = 'Stellar Insulations', updated_at = now()
 where opportunity_id = '774b08d0-e81a-49f8-bd1a-112ade6a6554'
   and company_id = 'a1ee82ba-6fa3-4332-ad44-31a6f143649d';

-- 2. The real one keeps the copy's phone and CRM contact id (only where it has none), so the CRM finds them next time.
update companies r
   set phone = case when coalesce(r.phone, '') = '' then c.phone else r.phone end,
       ghl_prospect_contact_id = coalesce(r.ghl_prospect_contact_id, c.ghl_prospect_contact_id)
  from companies c
 where r.id = '8fa1945b-23aa-4eb6-87af-e713d0590f5a' and c.id = 'a1ee82ba-6fa3-4332-ad44-31a6f143649d';

-- 3. The copy leaves Manage clients: its empty onboarding row goes, the business is archived.
delete from client_onboarding
 where company_id = 'a1ee82ba-6fa3-4332-ad44-31a6f143649d' and checklist = '{}'::jsonb;
update companies
   set archived_at = now(), merged_into_company_id = '8fa1945b-23aa-4eb6-87af-e713d0590f5a'
 where id = 'a1ee82ba-6fa3-4332-ad44-31a6f143649d' and archived_at is null;

commit;
