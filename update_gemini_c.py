import os

summary = """
## Phase 2: Batch 5c (Appointment Module)
* **Appointment List & Forms**:
  * Redesigned `appointment.blade.php`, `appointment_create.blade.php`, and `appointment_edit.blade.php`.
  * Applied `.lp-card`, `.lp-table`, `.lp-form-group`, `.lp-input`, and `.lp-btn` securely.
  * Preserved radio buttons logic (`type=new` vs `type=exists`) and JavaScript validation variables.
"""

filepath = 'Gemini.md'
if os.path.exists(filepath):
    with open(filepath, 'a') as f:
        f.write(summary)
