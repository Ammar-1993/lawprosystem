import os

summary = """
## Phase 2: Batch 5g (Admin Root Files)
* **Dashboard** (`index.blade.php`):
  * Applied `.lp-card` and `.lp-table`.
  * Safely ignored outer modal wrappers to prevent UI freezes.
* **My Account** (`profile.blade.php`):
  * Upgraded inputs while preserving Croppie image crop IDs and logic.
* **Change Password** (`change_password.blade.php`):
  * Standardized input styling using `.lp-form-group` and `.lp-input`.
"""

filepath = 'Gemini.md'
if os.path.exists(filepath):
    with open(filepath, 'a') as f:
        f.write(summary)
