with open(r'D:/Save/WorkBuddy/2026-06-10-10-15-28/forestry-app/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Find the last (3rd) nav-fab truncation point
positions = []
search = '<div class="nav-fab" onclick="goPage(\'scan\')">'
start = 0
while True:
    idx = content.find(search, start)
    if idx == -1:
        break
    positions.append(idx)
    start = idx + 1

print(f'Found {len(positions)} occurrences at positions: {positions}')
# We want the last one (page-mine's nav)
last_idx = positions[-1]
print('Content around last occurrence:')
print(content[last_idx:last_idx+300])
