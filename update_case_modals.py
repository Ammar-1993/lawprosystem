import os

def update_modal_file(filepath):
    with open(filepath, 'r') as f:
        content = f.read()

    # 1. Form Groups
    content = content.replace('class="form-group"', 'class="form-group lp-form-group"')

    # 2. Inputs
    content = content.replace('class="form-control"', 'class="form-control lp-input"')
    content = content.replace('class="form-control ', 'class="form-control lp-input ')
    
    # fix potential double replacement
    content = content.replace('lp-input lp-input', 'lp-input')
    content = content.replace('lp-form-group lp-form-group', 'lp-form-group')

    # 3. Buttons
    content = content.replace('class="btn btn-danger"', 'class="btn btn-danger lp-btn lp-btn-danger"')
    content = content.replace('class="btn btn-danger ', 'class="btn btn-danger lp-btn lp-btn-danger ')
    
    content = content.replace('class="btn btn-success"', 'class="btn btn-success lp-btn lp-btn-primary"')
    content = content.replace('class="btn btn-success ', 'class="btn btn-success lp-btn lp-btn-primary ')

    # dedup buttons
    content = content.replace('lp-btn lp-btn-danger lp-btn lp-btn-danger', 'lp-btn lp-btn-danger')
    content = content.replace('lp-btn lp-btn-primary lp-btn lp-btn-primary', 'lp-btn lp-btn-primary')

    with open(filepath, 'w') as f:
        f.write(content)

files = [
    'resources/views/admin/case/modal_next_date.blade.php',
    'resources/views/admin/case/modal_change_court.blade.php',
    'resources/views/admin/case/modal_change_priority.blade.php'
]

for file in files:
    if os.path.exists(file):
        update_modal_file(file)
