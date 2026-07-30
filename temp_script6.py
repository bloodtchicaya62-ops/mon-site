with open('c:/Users/TCHICAYA/Desktop/mon-site/maintenance-prev.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Nouveau script JavaScript pour diaporama automatique
new_script = '''<script>
// Diaporama automatique pour Maintenance Préventive
const maintenanceSlides = document.querySelectorAll('#maintenance-slideshow .slide');
let maintenanceCurrentSlide = 0;
let maintenanceSlideInterval;

function showMaintenanceSlide(n) {
    maintenanceSlides.forEach((slide, index) => {
        slide.style.display = index === n ? 'block' : 'none';
        slide.style.opacity = index === n ? '1' : '0';
        slide.style.transition = 'opacity 0.5s ease';
    });
    maintenanceCurrentSlide = n;
}

function nextMaintenanceSlide() {
    let newIndex = maintenanceCurrentSlide + 1;
    if (newIndex >= maintenanceSlides.length) newIndex = 0;
    showMaintenanceSlide(newIndex);
}

// Démarrer le diaporama automatique
maintenanceSlideInterval = setInterval(nextMaintenanceSlide, 5000);

// Options: arrêter le diaporama automatique quand on survole la section
const slideshow = document.getElementById('maintenance-slideshow');
if (slideshow) {
    slideshow.addEventListener('mouseenter', () => {
        clearInterval(maintenanceSlideInterval);
    });
    
    slideshow.addEventListener('mouseleave', () => {
        maintenanceSlideInterval = setInterval(nextMaintenanceSlide, 5000);
    });
}
</script>'''

# Trouver et remplacer le script existant
old_script_start = content.find('// Diaporama pour Maintenance Préventive')
if old_script_start != -1:
    # Trouver la fin du script (avant </script>)
    old_script_end = content.find('</script>', old_script_start)
    if old_script_end != -1:
        # Remplacer le script
        content = content[:old_script_start] + new_script + '\n</script>'
        print('✅ Script JavaScript mis à jour avec succès')
    else:
        print('❌ Impossible de trouver la balise de fermeture </script>')
else:
    print('❌ Impossible de trouver le début du script')

with open('c:/Users/TCHICAYA/Desktop/mon-site/maintenance-prev.html', 'w', encoding='utf-8') as f:
    f.write(content)

print('Fichier sauvegardé')
