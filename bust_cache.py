import os

def bust_cache_and_update():
    # Rename files
    try:
        if os.path.exists('./assets/styles.css'):
            os.rename('./assets/styles.css', './assets/theme.css')
        if os.path.exists('./assets/app.js'):
            os.rename('./assets/app.js', './assets/logic.js')
    except Exception as e:
        print("Rename skipped or failed:", e)

    # Update all HTML references
    for root, dirs, files in os.walk('.'):
        for file in files:
            if file.endswith('.html'):
                filepath = os.path.join(root, file)
                
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                content = content.replace('styles.css', 'theme.css')
                content = content.replace('app.js', 'logic.js')
                
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)

if __name__ == "__main__":
    bust_cache_and_update()
    print("Cache busted successfully.")
