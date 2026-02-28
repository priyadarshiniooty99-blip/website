import os

HEAD_INJECTION = """<script>
    const savedTheme = localStorage.getItem('theme') || 'light';
    document.documentElement.setAttribute('data-theme', savedTheme);
  </script>
</head>"""

# Using a generic class and targeting all elements with btn-primary for placing the toggle, or we can just find '</ul>' in the nav and add the li before it.
TOGGLE_INJECTION = """<li class="nav-item"><button class="theme-toggle" aria-label="Toggle theme" style="background: none; border: none; font-size: 1.25rem; cursor: pointer; padding: 0.25rem; margin-right: 0.5rem; transition: transform 0.2s;">🌓</button></li>
        </ul>"""

def update_html_files():
    for root, dirs, files in os.walk('.'):
        for file in files:
            if file.endswith('.html'):
                filepath = os.path.join(root, file)
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()

                # Replace <head> ending with the script
                if "const savedTheme" not in content:
                    content = content.replace("</head>", HEAD_INJECTION)

                # Add the toggle button to the nav list if not already there
                if 'class="theme-toggle"' not in content:
                    content = content.replace("</ul>", TOGGLE_INJECTION, 1) # Only replace the first </ul> which is the main nav

                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(content)
                    
    print("Successfully updated all HTML files with theme toggle logic.")

if __name__ == "__main__":
    update_html_files()
