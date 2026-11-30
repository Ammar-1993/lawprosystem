import os

files = [
    '/home/ammar/code/lawprosystem/resources/views/admin/case/running.blade.php',
    '/home/ammar/code/lawprosystem/resources/views/admin/case/important_cases.blade.php',
    '/home/ammar/code/lawprosystem/resources/views/admin/case/nb-cases.blade.php',
    '/home/ammar/code/lawprosystem/resources/views/admin/case/archived.blade.php'
]

for file in files:
    if os.path.exists(file):
        with open(file, 'r') as f:
            content = f.read()
        
        # Replace the class
        content = content.replace('class="nav nav-tabs bar_tabs"', 'class="nav nav-tabs lp-tabs"')
        
        with open(file, 'w') as f:
            f.write(content)
        print(f"Updated: {file}")
    else:
        print(f"Not found: {file}")
