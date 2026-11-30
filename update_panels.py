import os

# List of files to process
files_to_process = [
    'resources/views/admin/index.blade.php',
    'resources/views/admin/case/client_case_list.blade.php',
    'resources/views/admin/case/important_cases.blade.php',
    'resources/views/admin/case/view/view_case_history.blade.php',
    'resources/views/admin/case/view/view_case_transfer.blade.php',
    'resources/views/admin/case/view/transfer.blade.php',
    'resources/views/admin/case/view/view_case_details.blade.php',
    'resources/views/admin/case/edit_case.blade.php',
    'resources/views/admin/case/running.blade.php',
    'resources/views/admin/case/add_case.blade.php',
    'resources/views/admin/case/archived.blade.php',
    'resources/views/admin/case/nb-cases.blade.php',
    'resources/views/admin/expence/expense.blade.php',
    'resources/views/admin/expence/expense_edit.blade.php',
    'resources/views/admin/expence/expense_create.blade.php',
    'resources/views/admin/expence/expense_view.blade.php',
    'resources/views/admin/expence/expense_type.blade.php',
    'resources/views/admin/vendor/vendor_account.blade.php',
    'resources/views/admin/vendor/vendor_create.blade.php',
    'resources/views/admin/vendor/expense_edit.blade.php',
    'resources/views/admin/vendor/vendor_view.blade.php',
    'resources/views/admin/vendor/vendor_edit.blade.php',
    'resources/views/admin/change_password.blade.php',
    'resources/views/admin/appointment/appointment.blade.php',
    'resources/views/admin/appointment/appointment_edit.blade.php',
    'resources/views/admin/appointment/appointment_create.blade.php',
    'resources/views/admin/profile.blade.php'
]

# Track changed files
changed_files = []

for filepath in files_to_process:
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            content = f.read()
            original_content = content

        # Replace x_panel lp-card with x_panel lp-panel
        content = content.replace('class="x_panel lp-card"', 'class="x_panel lp-panel"')
        
        # In archived.blade.php, add lp-table to the table
        if 'archived.blade.php' in filepath:
            content = content.replace('<table id="case_list" class="table row-border" style="width:100%">', '<table id="case_list" class="table lp-table row-border" style="width:100%">')
            content = content.replace('<table id="case_list" class="table" style="width:100%">', '<table id="case_list" class="table lp-table" style="width:100%">')
            # Just in case it's a different variant:
            content = content.replace('class="table row-border"', 'class="table lp-table row-border"')

        if content != original_content:
            with open(filepath, 'w') as f:
                f.write(content)
            changed_files.append(filepath)

print("Changed files:")
for f in changed_files:
    print(f)
