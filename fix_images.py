import os
import re
import shutil

base_dir = r"D:\Даня\Нова папка (3)"

def process_file(html_filename, original_folder, prefix):
    html_path = os.path.join(base_dir, html_filename)
    if not os.path.exists(html_path):
        print(f"{html_path} not found")
        return
        
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    matches = re.findall(r'src="\./public/(Image[^"]*\.png)"', content)
    unique_matches = set(matches)
    
    for img_name in unique_matches:
        original_img_path = os.path.join(base_dir, original_folder, 'public', img_name)
        if os.path.exists(original_img_path):
            new_img_name = f"{prefix}_{img_name}"
            new_img_path = os.path.join(base_dir, 'public', new_img_name)
            
            shutil.copy2(original_img_path, new_img_path)
            content = content.replace(f'src="./public/{img_name}"', f'src="./public/{new_img_name}"')
        else:
            print(f"Warning: {original_img_path} not found")
            
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(content)

process_file('index.html', 'index', 'index')
process_file('About.html', 'about', 'about')
process_file('Project.html', 'project', 'project')

print("Done fixing images.")
