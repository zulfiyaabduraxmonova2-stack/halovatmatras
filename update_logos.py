import glob
import os

header_logo_old = """            <a href="index.html" class="logo">
                <div class="logo-icon">h</div>
                <div class="logo-text">
                    <span class="logo-title">HALOVAT&reg;</span>
                    <span class="logo-slogan">Baxtli hayot sari</span>
                </div>
            </a>"""

header_logo_new = """            <a href="index.html" class="logo">
                <img src="logo.png" alt="HALOVAT Logo" class="brand-logo">
            </a>"""

footer_logo_old = """                    <a href="index.html" class="logo" style="color: white; margin-bottom: 20px;">
                        <div class="logo-icon" style="background: white; color: var(--primary);">h</div>
                        <div class="logo-text">
                            <span class="logo-title" style="color: white;">HALOVAT&reg;</span>
                            <span class="logo-slogan" style="color: rgba(255,255,255,0.7);">Baxtli hayot sari</span>
                        </div>
                    </a>"""

footer_logo_new = """                    <a href="index.html" class="logo footer-brand-container">
                        <img src="logo.png" alt="HALOVAT Logo">
                    </a>"""

favicon_old = """    <script src="https://unpkg.com/lucide@latest"></script>
    <link rel="stylesheet" href="style.css">"""

favicon_new = """    <script src="https://unpkg.com/lucide@latest"></script>
    <link rel="stylesheet" href="style.css">
    <link rel="icon" type="image/png" href="logo.png">"""

files = glob.glob("*.html")
success_count = 0
for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Replace header
    content = content.replace(header_logo_old, header_logo_new)
    # Replace footer
    content = content.replace(footer_logo_old, footer_logo_new)
    # Replace favicon
    content = content.replace(favicon_old, favicon_new)
    
    with open(file, 'w', encoding='utf-8') as f:
        f.write(content)
    success_count += 1

print(f"Successfully updated logos in {success_count} HTML files.")
