import re

with open('c:/Users/TCHICAYA/Desktop/mon-site/maintenance-prev.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Trouver et supprimer la section slide-indicators (indicateurs)
# La section commence par "div class="slide-indicators" et finit par </div>
idx = content.find('slide-indicators')
if idx != -1:
    # Chercher le début (div class="slide-indicators")
    start_div = content.find('div class="slide-indicators"', idx)
    if start_div != -1:
        # Chercher la fin </div>
        end_div = content.find('</div>', start_div)
        if end_div != -1:
            # Extraire et afficher ce qui sera supprimé
            section_to_remove = content[start_div:end_div+6]
            print('Section à supprimer:')
            print(section_to_remove)
            print()
            
            # Supprimer la section
            content = content[:start_div] + content[end_div+6:]
            print('✅ Section supprimée avec succès')
        else:
            print('❌ Impossible de trouver la balise de fermeture </div>')
    else:
        print('❌ Impossible de trouver le div')
else:
    print('❌ Section slide-indicators non trouvée')

with open('c:/Users/TCHICAYA/Desktop/mon-site/maintenance-prev.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Fichier sauvegardé')
