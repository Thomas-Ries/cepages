# Cépages & arômes

PWA de révision : 25 fiches mémo cépages (13 France + 12 monde), entraînement à l'aveugle
et 8 fiches vinification (contenants et élevage). Charte sobre : fond clair, accent bordeaux,
zéro emoji. Splash animé (grappe riesling) à l'ouverture.

## Stack

Vue 3 (composition API) + Vite + Tailwind CSS v4. Aucune autre dépendance.

## Dév

    npm install
    npm run dev

## Build & préview

    npm run build
    npm run preview

Le service worker n'est enregistré qu'en build (`import.meta.env.PROD`).
## Déploiement — Cloudflare Pages (Direct Upload)

1. Générer les icônes PNG puis builder :

       python3 tools/make_icons.py
       npm install
       npm run build

2. Déployer le dossier dist/ :

       npx wrangler pages deploy dist --project-name cepages

   (ou glisser-déposer dist/ sur dash.cloudflare.com → Workers & Pages → Create → Pages → Upload assets)

Après un déploiement, rouvrir la PWA deux fois : le service worker (skipWaiting)
se met à jour au deuxième lancement.

## Icônes PNG

`public/icons/icon.svg` est la source. Pour (re)générer les PNG (192, 512, apple-touch) :

    python3 tools/make_icons.py

(à refaire si la grappe change ; PNG pur Python, aucune dépendance).

## Données

- `src/data/cepages.js` : les 25 cépages (nez jeune/âge, palais, visages, à l'aveugle,
  accord, à retenir, robe + couleur de la grappe).
- `src/data/vinification.js` : les 8 fiches contenants.
