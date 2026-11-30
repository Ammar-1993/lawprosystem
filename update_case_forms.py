import os

def update_form_file(filepath):
    with open(filepath, 'r') as f:
        content = f.read()

    # 1. Panels
    content = content.replace('class="x_panel"', 'class="x_panel lp-card"')

    # 2. Form Groups
    content = content.replace('class="form-group"', 'class="form-group lp-form-group"')
    content = content.replace('class="col-md-4 col-sm-12 col-xs-12 form-group"', 'class="col-md-4 col-sm-12 col-xs-12 form-group lp-form-group"')
    content = content.replace('class="col-md-6 col-sm-12 col-xs-12 form-group"', 'class="col-md-6 col-sm-12 col-xs-12 form-group lp-form-group"')
    content = content.replace('class="col-md-12 col-sm-12 col-xs-12 form-group"', 'class="col-md-12 col-sm-12 col-xs-12 form-group lp-form-group"')
    content = content.replace('class="col-md-3 col-sm-12 col-xs-12 form-group"', 'class="col-md-3 col-sm-12 col-xs-12 form-group lp-form-group"')
    content = content.replace('class="col-md-9 col-sm-12 col-xs-12 form-group"', 'class="col-md-9 col-sm-12 col-xs-12 form-group lp-form-group"')
    content = content.replace('class="form-group pull-right"', 'class="form-group lp-form-group pull-right"')
    content = content.replace('class="form-group pull-right top_search"', 'class="form-group lp-form-group pull-right top_search"')

    # 3. Inputs
    content = content.replace('class="form-control"', 'class="form-control lp-input"')
    content = content.replace('class="form-control ', 'class="form-control lp-input ')
    
    # fix potential double replacement
    content = content.replace('lp-input lp-input', 'lp-input')
    content = content.replace('lp-form-group lp-form-group', 'lp-form-group')

    # 4. Buttons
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

files = [
    'resources/views/admin/case/add_case.blade.php',
    'resources/views/admin/case/edit_case.blade.php'
]

for file in files:
    if os.path.exists(file):
        update_form_file(file)
