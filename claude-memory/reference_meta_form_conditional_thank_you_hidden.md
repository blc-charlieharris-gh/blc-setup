---
name: reference-meta-form-conditional-thank-you-hidden
description: Meta lead forms with conditional logic (e.g. INSTALLRHUB-DTO-V5) return no thank_you_page in the API; don't report "no button"
metadata:
  type: reference
---
Graph API `leadgen_forms` / form `?fields=thank_you_page` returns nothing at all for forms built with conditional logic
in Ads Manager (INSTALLRHUB-DTO-V5, 2342514269887066, 11-17). Its end screen does have a website button
(installrhub.com/go/qdjkg4k, now -> /book-demo). Absent field = can't see, not "no button": ask Charlotte or check in
Ads Manager. Related: [[feedback_lead_forms_verify_number_always]] (conditional logic is Ads Manager only).
