import os

def extract_and_create_files(markdown_path):
    print(f"Reading {markdown_path}")
    with open(markdown_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split by the specific marker
    sections = content.split("--- FILE: ")
    
    # First section is just the intro/audit, we skip it
    for section in sections[1:]:
        # Find exactly where the filename ends and the code block begins
        header_end = section.find("---")
        if header_end == -1: continue
        
        file_path = section[:header_end].strip()
        
        # Clean up any leading/trailing slashes for os.path manipulation, 
        # assume the root is the current directory where this script is run
        if file_path.startswith('/site/'):
            file_path = file_path[6:] # remove /site/
        
        # Now find the code block content
        code_start = section.find("```", header_end)
        if code_start == -1: continue
        
        # skip the language tag (e.g., ```html\n)
        newline_after_code_start = section.find("\n", code_start)
        code_end = section.find("```", newline_after_code_start)
        
        if newline_after_code_start == -1 or code_end == -1: continue
        
        file_content = section[newline_after_code_start+1:code_end]
        
        # Ensure directory exists
        dir_name = os.path.dirname(file_path)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)
            
        print(f"Writing to {file_path}")
        with open(file_path, 'w', encoding='utf-8') as out_f:
            out_f.write(file_content)

if __name__ == "__main__":
    artifact_path = r"C:\Users\Priyadarshini Maha\.gemini\antigravity\brain\14288a0f-d05d-466b-bc1a-9ed190d4572c\artifacts\site_architecture_and_blueprint.md"
    extract_and_create_files(artifact_path)
    print("Done generating layout.")
