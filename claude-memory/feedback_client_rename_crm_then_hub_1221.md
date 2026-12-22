---
name: client-rename-crm-then-hub-1221
description: Charlotte asks Claude to rename a client; change the CRM business first, then carry it over the whole Hub; no Change name button wanted
metadata:
  type: feedback
---

When a client's name changes, Charlotte asks Claude to do it (21 Dec 2026). Claude does both sides: the CRM business first, then every copy in the Hub, then checks the new name shows everywhere.

**Why:** she turned down a "Change name" button on the Hub client card: "I'll just ask you to do it because it needs doing from the CRM, and then we need to make sure it's applied over the hub."

**How to apply:**
- CRM: the connector is read only. Use the browser pane: business page > Contact details > Edit details > Company name > Save company details, then check with the `business` lookup.
- Hub: one SQL file run on merge. Pattern: `supabase/migrations/20261221160000_rename_cp_heating.sql`. Places: `companies.company_name`, `hub_clients.company_name` and its form_data, `crew_clients.name`, `clients.name`, `mailing_contacts.company_name`, `installer_prospects.company_name`, `hub_crm_deals.client_name`, open task titles, and form labels (see the repo note `feedback_client_rename_every_copy_of_the_name.md`).
- Keep the registered company name as a team note on the client card.
- Check the exact wording ("&" or "and") with her before it goes on a logo or website.
