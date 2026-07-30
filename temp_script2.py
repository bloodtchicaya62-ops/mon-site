import re

with open('c:/Users/TCHICAYA/Desktop/mon-site/maintenance-prev.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Supprimer la section slideshow-controls (boutons)
pattern1 = r'<div class="slideshow-controls">.*?</div>'
content = re.sub(pattern1, '', content, flags=re.DOTALL)

# Supprimer la section slide-indicators (indicateurs)
pattern2 = r'<div class="slide-indicators">.*?</div>'
content = re.sub(pattern2, '', content, flags=re.DOTALL)

print('Boutons et indicateurs supprimés avec succès')

with open('c:/Users/TCHICAYA/Desktop/mon-site/maintenance-prev.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Fichier sauvegardé')
