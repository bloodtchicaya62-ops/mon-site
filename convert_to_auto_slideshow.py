import os

# Liste des fichiers à modifier
files_to_modify = [
    'reparation-urgence.html',
    'entretien-consommables.html',
    'optimisation-performance.html',
    'controle-technique.html',
    'support-technique.html'
]

# Nouveau script JavaScript pour diaporama automatique
new_script = '''<script>
// Diaporama automatique
const slides = document.querySelectorAll('#slideshow .slide');
let currentSlide = 0;
let slideInterval;

function showSlide(n) {
    slides.forEach((slide, index) => {
        slide.style.display = index === n ? 'block' : 'none';
        slide.style.opacity = index === n ? '1' : '0';
        slide.style.transition = 'opacity 0.5s ease';
    });
    currentSlide = n;
}

function nextSlide() {
    let newIndex = currentSlide + 1;
    if (newIndex >= slides.length) newIndex = 0;
    showSlide(newIndex);
}

// Démarrer le diaporama automatique
slideInterval = setInterval(nextSlide, 5000);

// Options: arrêter le diaporama automatique quand on survole la section
const slideshow = document.getElementById('slideshow');
if (slideshow) {
    slideshow.addEventListener('mouseenter', () => {
        clearInterval(slideInterval);
    });

    slideshow.addEventListener('mouseleave', () => {
        slideInterval = setInterval(nextSlide, 5000);
    });
}
</script>'''

for filename in files_to_modify:
    filepath = os.path.join('c:/Users/TCHICAYA/Desktop/mon-site', filename)
    
    if not os.path.exists(filepath):
        print(f'❌ Fichier {filename} non trouvé')
        continue
    
    print(f'\nTraitement de {filename}...')
    
    try:
        # Lire le fichier
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Supprimer les boutons manuels (.slideshow-controls)
        content = content.replace('<div class="slideshow-controls">', '')
        content = content.replace('<div class="slideshow-controls">', '')  # Double check
        
        # Supprimer les indicateurs (.slide-indicators)
        idx = content.find('div class="slide-indicators"')
        if idx != -1:
            end_div = content.find('</div>', idx)
            if end_div != -1:
                content = content[:idx] + content[end_div+6:]
                print('  ✅ Indicateurs supprimés')
        
        # Remplacer le script JavaScript
        old_script_start = content.find('// Diaporama pour')
        if old_script_start != -1:
            old_script_end = content.find('</script>', old_script_start)
            if old_script_end != -1:
                content = content[:old_script_start] + new_script + '\n</script>'
                print('  ✅ Script JavaScript mis à jour')
            else:
                print('  ❌ Impossible de trouver la balise de fermeture </script>')
        else:
            print('  ⚠️ Script non trouvé (peut-être déjà converti ou différent)')
        
        # Sauvegarder le fichier
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f'  ✅ {filename} mis à jour avec succès')
        
    except Exception as e:
        print(f'  ❌ Erreur avec {filename}: {e}')

print('\n✅ Toutes les conversions terminées !')
