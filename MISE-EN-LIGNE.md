# Mettre le site en ligne (Cloudflare Pages, gratuit)

## 1. Personnaliser (2 min)
Ouvre index.html, cherche "À MODIFIER" (vers la fin) et change :
- name / short / sub : le nom de l'entreprise
- email / urgentEmail : ex. contact@tondomaine.com
- (pas de téléphone : l'urgence passe par courriel et formulaire)
- web3formsKey : voir étape 4 (optionnel au début)

## 2. Mettre en ligne
1. dash.cloudflare.com > Workers & Pages > Create application
2. Get started > Drag and drop your files
3. Nom du projet : ex. dfir-consulting > glisser le dossier "site" > Deploy site
4. Le site est en ligne sur dfir-consulting.pages.dev

Mise à jour plus tard : projet > Create a new deployment > re-glisser le dossier.

## 3. Relier ton domaine
1. Projet > Custom domains > Set up a custom domain
2. Tape www.tondomaine.com (puis refais pour tondomaine.com)
3. Si le domaine est chez Cloudflare : c'est automatique.
   Sinon : Cloudflare te donne un enregistrement CNAME à copier chez ton registraire (ex. www -> dfir-consulting.pages.dev).
4. HTTPS est activé tout seul (quelques minutes).

Attention : ne touche pas aux enregistrements MX (ceux de Google Workspace pour tes courriels).

## 4. Formulaire de contact
Sans clé : le formulaire ouvre le logiciel de courriel du visiteur.
Avec clé (mieux) : web3forms.com > entre contact@tondomaine.com > tu reçois une clé par courriel > colle-la dans web3formsKey > redéploie. Les demandes arrivent directement dans ta boîte.

## 5. Flux en direct : carte des attaques et ransomware watch (optionnel)
Sans rien faire : la carte affiche des tendances illustratives, et le ransomware watch essaie de lire RansomLook en direct, sinon il montre un instantané réel daté.
Pour du direct fiable :
1. Cloudflare > Workers & Pages > Create > Worker > Hello World > Deploy, puis Edit code.
2. Colle le contenu de worker-attaques.js (fourni à côté du dossier site) > Deploy.
3. Dans le bloc CONFIG en bas d'index.html :
   liveFeed:   "https://<ton-worker>.workers.dev/attaques"
   ransomFeed: "https://<ton-worker>.workers.dev/ransomware"
4. Redéploie le site. Gratuit (100 000 requêtes par jour), cache de 10 minutes.
Sources : Feodo Tracker (abuse.ch) et RansomLook (licence CC BY 4.0 : la mention de la source sous le tableau doit rester).

## 6. Prise de rendez-vous (appel découverte 30 min)
Option gratuite avec Google Workspace : Google Agenda > Créer > Agenda de réservation > durée 30 min > Enregistrer > Partager > copier le lien.
Ou Calendly (gratuit pour 1 type de rendez-vous) : créer un événement de 30 min > copier le lien.
Colle le lien dans bookingUrl (bloc CONFIG). Vide = le bouton préremplit le formulaire de contact.

## 7. Guide PDF (prospects)
Les fichiers sont dans le dossier guide/ (FR et EN). Chaque téléchargement t'envoie le courriel du visiteur par Web3Forms (si la clé web3formsKey est remplie), avec son consentement oui/non.
Le PDF porte le nom provisoire « DFIR Consulting » : quand le nom final est choisi, demande-moi de le régénérer.

## 8. Référencement Google
1. Remplace www.dfir-consulting.com par ton vrai domaine dans index.html (balises canonical, og:url, JSON-LD), robots.txt et sitemap.xml.
2. Google Search Console (search.google.com/search-console) > Ajouter une propriété > Domaine > copie l'enregistrement TXT dans le DNS Cloudflare > Valider.
3. Search Console > Sitemaps > ajoute sitemap.xml.

## 9. Statistiques de visite (qui vient sur le site)
Le plus simple : Cloudflare > ton projet Pages > Metrics > Web Analytics > Enable. Rien à coller.
Sinon : Cloudflare > Analytics & Logs > Web Analytics > Add a site > copie le token dans cfAnalyticsToken.
Sans cookie : pays, pages vues, appareils, sources de trafic. Pas de nom de personne (c'est voulu, et conforme à la Loi 25).

## 10. Légal (Loi 25)
Remplis privacyOfficer (nom du responsable de la protection des renseignements personnels, par défaut toi en tant que dirigeant). La page est accessible depuis le pied de page (Conditions d'utilisation, Confidentialité, Cookies).
Fais relire la politique par ton avocat ou ton assureur avant la mise en ligne.
