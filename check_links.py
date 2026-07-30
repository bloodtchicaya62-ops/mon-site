with open('c:/Users/TCHICAYA/Desktop/mon-site/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

service_pages = [
    'maintenance-prev.html',
    'reparation-urgence.html',
    'entretien-consommables.html',
    'optimisation-performance.html',
    'controle-technique.html',
    'support-technique.html'
]

print('=== Liens vers les pages de service dans index.html ===')
for page in service_pages:
    start = content.find(f'href="{page}"')
    if start != -1:
        start_context = max(0, start - 50)
        end_context = min(len(content), start + 100)
        print(f'{page}: LIEN TROUVÉ')
        print(f'  ...{content[start_context:end_context]}...')
        print()
    else:
        print(f'{page}: ❌ LIEN NON TROUVÉ')
