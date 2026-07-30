with open('c:/Users/TCHICAYA/Desktop/mon-site/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Mapping des anciens noms vers les nouveaux noms
links_to_update = {
    'maintenance-prev.html': 'maintenance-prev-v2.html',
    'reparation-urgence.html': 'reparation-urgence-v2.html',
    'entretien-consommables.html': 'entretien-consommables-v2.html',
    'optimisation-performance.html': 'optimisation-performance-v2.html',
    'controle-technique.html': 'controle-technique-v2.html',
    'support-technique.html': 'support-technique-v2.html'
}

print('=== Mise à jour des liens dans index.html ===')
for old_link, new_link in links_to_update.items():
    if old_link in content:
        # Remplacer le lien
        content = content.replace(f'href="{old_link}"', f'href="{new_link}"')
        print(f'✅ {old_link} → {new_link}')
    else:
        print(f'⚠️ {old_link} non trouvé')

# Sauvegarder le fichier
with open('c:/Users/TCHICAYA/Desktop/mon-site/index.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('\n✅ Liens mis à jour !')
