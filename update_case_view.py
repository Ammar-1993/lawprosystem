import os
import glob

def update_view_file(filepath):
    with open(filepath, 'r') as f:
        content = f.read()

    # 1. Panels
    content = content.replace('class="x_panel"', 'class="x_panel lp-card"')

    # 2. Table
    content = content.replace('class="table"', 'class="table lp-table"')
    content = content.replace('class="table ', 'class="table lp-table ')
    content = content.replace('lp-table lp-table', 'lp-table')

    # 3. Form Groups
    content = content.replace('class="form-group"', 'class="form-group lp-form-group"')

    # 4. Inputs
    content = content.replace('class="form-control"', 'class="form-control lp-input"')
    content = content.replace('class="form-control ', 'class="form-control lp-input ')
    content = content.replace('lp-input lp-input', 'lp-input')
    content = content.replace('lp-form-group lp-form-group', 'lp-form-group')

    # 5. Buttons
    content = content.replace('class="btn btn-danger"', 'class="btn btn-danger lp-btn lp-btn-danger"')
    content = content.replace('class="btn btn-danger ', 'class="btn btn-danger lp-btn lp-btn-danger ')
    
    content = content.replace('class="btn btn-success"', 'class="btn btn-success lp-btn lp-btn-primary"')
    content = content.replace('class="btn btn-success ', 'class="btn btn-success lp-btn lp-btn-primary ')

    content = content.replace('class="btn btn-primary"', 'class="btn btn-primary lp-btn lp-btn-primary"')
    content = content.replace('class="btn btn-primary ', 'class="btn btn-primary lp-btn lp-btn-primary ')

    # dedup buttons
    content = content.replace('lp-btn lp-btn-danger lp-btn lp-btn-danger', 'lp-btn lp-btn-danger')
    content = content.replace('lp-btn lp-btn-primary lp-btn lp-btn-primary', 'lp-btn lp-btn-primary')

    with open(filepath, 'w') as f:
        f.write(content)

files = glob.glob('resources/views/admin/case/view/*.blade.php')

for file in files:
    if os.path.exists(file):
        update_view_file(file)
