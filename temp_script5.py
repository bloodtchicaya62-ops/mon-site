with open('c:/Users/TCHICAYA/Desktop/mon-site/maintenance-prev.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Chercher la section slide-indicators
start_div = content.find('div class="slide-indicators"')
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
    print('❌ Section slide-indicators non trouvée')

with open('c:/Users/TCHICAYA/Desktop/mon-site/maintenance-prev.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Fichier sauvegardé')
