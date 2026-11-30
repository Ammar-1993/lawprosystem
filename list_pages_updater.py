import os
import glob

def update_list_file(filepath):
    with open(filepath, 'r') as f:
        content = f.read()

    # 1. Panels
    content = content.replace('class="x_panel"', 'class="x_panel lp-card"')

    # 2. Table
    content = content.replace('class="table"', 'class="table lp-table"')

    # 3. Inputs
    content = content.replace('class="form-control"', 'class="form-control lp-input"')
    content = content.replace('class="form-control ', 'class="form-control lp-input ')
    
    # fix potential double replacement
    content = content.replace('lp-input lp-input', 'lp-input')

    # 4. Buttons
    content = content.replace('class="btn btn-danger"', 'class="btn btn-danger lp-btn lp-btn-danger"')
    content = content.replace('class="btn btn-success"', 'class="btn btn-success lp-btn lp-btn-primary"')
    content = content.replace('class="btn btn-primary"', 'class="btn btn-primary lp-btn lp-btn-primary"')
    content = content.replace('class="btn btn-info"', 'class="btn btn-info lp-btn lp-btn-secondary"')

    with open(filepath, 'w') as f:
        f.write(content)

files = [
    'resources/views/admin/case/running.blade.php',
    'resources/views/admin/case/archived.blade.php',
    'resources/views/admin/case/important_cases.blade.php',
    'resources/views/admin/case/nb-cases.blade.php',
    'resources/views/admin/case/client_case_list.blade.php'
]

for file in files:
    if os.path.exists(file):
        update_list_file(file)

