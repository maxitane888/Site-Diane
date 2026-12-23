# Site de Diane-Victoire — portfolio de pâtisserie

Site vitrine **strictement non commercial** (aucun prix, aucune commande, aucune livraison).
Site statique Astro, hébergé sur Vercel, mis à jour depuis le téléphone avec Pages CMS.

## Lancer en local

```bash
npm install
npm run dev        # http://localhost:4321
npm run build      # génère dist/
```

## Où sont les contenus

| Quoi | Fichier |
|---|---|
| Une création (nom, catégorie, photo, composition) | `src/content/creations/*.md` |
| Photos des créations | `src/assets/creations/` |
| Prénom, accroche, Instagram, texte « À propos », formulaire | `src/data/site.json` |
| Portrait | `src/assets/diane.jpg` |

- La **composition** se note du dessus du gâteau vers la base, une couche par ligne.
- `accueil: true` sur une seule création = la photo de l'écran d'accueil.
- `provisoire: true` = composition à faire vérifier par Diane (non affiché sur le site).
- Les nouvelles créations s'affichent automatiquement en premier dans la galerie.

## Ajouter une création depuis le téléphone (Pages CMS)

1. Aller sur https://app.pagescms.org et se connecter avec le compte GitHub qui a accès au dépôt.
2. Ouvrir le dépôt, puis **Créations → Ajouter**.
3. Photo, nom, catégorie, couches de la composition → **Enregistrer**.
4. Vercel republie le site tout seul en environ une minute.

## Formulaire de contact (facultatif)

Sans réglage, la section Contact affiche seulement le bouton Instagram.
Pour activer le formulaire : créer un formulaire gratuit sur https://formspree.io (avec l'e-mail d'un parent),
puis copier son identifiant (ex. `xyzabcd`) dans `formspree` de `src/data/site.json`.

## Mentions légales

Renseigner `responsablePublication` (le parent responsable) dans `src/data/site.json`.

## Photos sources

`_sources/` (non publié) : photos d'origine, versions fond crème générées avec Gemini, portrait.
`scripts/preparer-photos.py` a servi à préparer le premier lot ; inutile pour les ajouts suivants.
