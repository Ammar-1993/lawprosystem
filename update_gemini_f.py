import os

summary = """
## Phase 2: Batch 5f (Expense Module)
* **Expense Management**:
  * Redesigned all files in `resources/views/admin/expence/` including `expense.blade.php`, `expense_create.blade.php`, and `expense_edit.blade.php`.
  * Applied `.lp-card`, `.lp-table`, `.lp-form-group`, `.lp-input`, and `.lp-btn`.
  * Preserved IDs required for JavaScript calculations (`qty`, `rate`, `amount`, `subTotal`, `tax`, `taxVal`, `grandTotal`).
* **Expense Action Modals**:
  * Upgraded `modal_expense_paid.blade.php`, `payment-made-history.blade.php`, `payment_histroy_modal.blade.php`, and `payment_receive_modal.blade.php`.
"""

filepath = 'Gemini.md'
if os.path.exists(filepath):
    with open(filepath, 'a') as f:
        f.write(summary)
