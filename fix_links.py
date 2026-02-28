import os
import glob

# Walk through all html files
for root, dirs, files in os.walk('.'):
    for file in files:
        if file.endswith('.html'):
            filepath = os.path.join(root, file)
            # Calculate depth relative to site root (which is '.')
            rel_path = os.path.relpath(filepath, '.')
            depth = rel_path.count(os.sep)
            
            # If depth is 0 (e.g. index.html), prefix is './'
            # If depth is 1 (e.g. features/index.html), prefix is '../'
            # If depth is 2 (e.g. features/lead-management/index.html), prefix is '../../'
            if depth == 0:
                prefix = './'
            else:
                prefix = '../' * depth
            
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # replace "/site/" with prefix
            content = content.replace('href="/site/', f'href="{prefix}')
            content = content.replace('src="/site/', f'src="{prefix}')
            
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)

print("Links updated to relative paths successfully.")
