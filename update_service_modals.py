import os

def update_file(filepath):
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return

    with open(filepath, 'r') as f:
        content = f.read()
        original_content = content

    # Add lp-form-group
    content = content.replace('class="col-md-12 col-sm-12 col-xs-12 form-group"', 'class="col-md-12 col-sm-12 col-xs-12 form-group lp-form-group"')
    
    # Add lp-input
    content = content.replace('class="form-control"', 'class="form-control lp-input"')
    
    # Add lp-btn to buttons
    content = content.replace('class="btn btn-danger"', 'class="btn btn-danger lp-btn lp-btn-danger"')
    content = content.replace('class="btn btn-success shadow"', 'class="btn btn-success shadow lp-btn lp-btn-primary"')
    
    if content != original_content:
        with open(filepath, 'w') as f:
            f.write(content)
        print(f"Updated: {filepath}")
    else:
        print(f"No changes needed: {filepath}")

update_file('/home/ammar/code/lawprosystem/resources/views/admin/service/create.blade.php')
update_file('/home/ammar/code/lawprosystem/resources/views/admin/service/edit.blade.php')
