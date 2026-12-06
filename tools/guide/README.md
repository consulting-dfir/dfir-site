# Générer les guides PDF

Contenu : fr.json et en.json. Mise en page (DA du site) : gen.py.

    npm pack @fontsource/ibm-plex-sans @fontsource/ibm-plex-mono   # dans /tmp/fonts, puis décompresser chaque .tgz dans un dossier du même nom
    python3 gen.py fr.json /tmp/pdfgen/fr.html && python3 gen.py en.json /tmp/pdfgen/en.html
    node pdf.js        # Playwright, écrit les PDF dans /tmp/pdfgen, à copier dans guide/
