import re

with open('c:/Users/TCHICAYA/Desktop/mon-site/maintenance-prev.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Supprimer la section slideshow-controls
pattern = r'<div class="slideshow-controls">.*?</div>'
content = re.sub(pattern, '', content, flags=re.DOTALL)

print('Boutons supprimés avec succès')

with open('c:/Users/TCHICAYA/Desktop/mon-site/maintenance-prev.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Fichier sauvegardé')
