import os

filepath = 'resources/views/admin/index.blade.php'
with open(filepath, 'r') as f:
    content = f.read()

# Fix the tile-stats classes that lost lp-card
content = content.replace('class="tile-stats lp-card--clients"', 'class="tile-stats lp-card lp-card--clients"')
content = content.replace('class="tile-stats lp-card--cases"', 'class="tile-stats lp-card lp-card--cases"')
content = content.replace('class="tile-stats lp-card--urgent"', 'class="tile-stats lp-card lp-card--urgent"')
content = content.replace('class="tile-stats lp-card--archived"', 'class="tile-stats lp-card lp-card--archived"')

with open(filepath, 'w') as f:
    f.write(content)
