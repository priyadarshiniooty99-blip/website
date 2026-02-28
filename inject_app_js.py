import os

def inject_app_js():
    for root, dirs, files in os.walk('.'):
        for file in files:
            if file.endswith('.html'):
                filepath = os.path.join(root, file)
                
                # Calculate depth
                rel_path = os.path.relpath(filepath, '.')
                depth = rel_path.count(os.sep)
                prefix = './' if depth == 0 else '../' * depth
                
                app_js_path = f"{prefix}assets/app.js"
                script_tag = f'<script src="{app_js_path}" defer></script>\n</body>'
                
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Make sure it's not already injected
                if 'app.js' not in content:
                    content = content.replace('</body>', script_tag)
                    
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(content)

if __name__ == "__main__":
    inject_app_js()
    print("Injected app.js successfully.")
