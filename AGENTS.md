# Consignes pour les agents (IA de code) qui modifient ce dépôt

- Site statique, une page : tout est dans index.html (HTML, CSS, JS). Pas de build. Cloudflare Pages publie la racine à chaque push sur main.
- Routage par hash : #incident, #soc, #cti, #forensique, #dlp, #vuln, #veille, #legal. L'accueil résume les services.
- Bilingue : tout nouveau texte français doit avoir sa traduction dans le dictionnaire EN du script.
- Réglages (nom, courriels, clés, liens) : bloc CONFIG "À MODIFIER" en bas d'index.html. Aucune clé secrète dans le dépôt.
- Ton : clair, pour des cabinets et PME, pas de jargon inutile. Pas de numéro de téléphone. Dire « nos analystes », sans niveaux N1/N2/N3. Aucun nom de partenaire ou client inventé.
- Guides PDF : sources dans tools/guide (voir son README).
- Quand le contenu change (services, FAQ, contact), mettre à jour aussi llms.txt, llms-full.txt et le JSON-LD dans le <head>.
- Domaine : consulting-dfir.com (sans www). Garder le même partout (index.html, robots.txt, sitemap.xml, llms*.txt).
