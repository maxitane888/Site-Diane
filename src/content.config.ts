import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

export const CATEGORIES = ['Entremets', 'Tartes', 'Petits gâteaux', "Trompe-l'œil & assiettes"] as const;

const creations = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/creations' }),
  schema: ({ image }) =>
    z.object({
      titre: z.string(),
      categorie: z.enum(CATEGORIES),
      photo: image(),
      // du dessus du gateau vers la base
      composition: z.array(z.string()).default([]),
      // plus grand = affiche plus haut ; vide = nouvelle creation, affichee en premier
      ordre: z.number().optional(),
      accueil: z.boolean().default(false),
      provisoire: z.boolean().optional(),
    }),
});

export const collections = { creations };
