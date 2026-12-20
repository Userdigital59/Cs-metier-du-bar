# Last Call · CS Métiers du Bar — Prompts des images à créer

**Public :** concepteur (Romain) · **Usage :** génération d'images (Gemini, ChatGPT, Midjourney, Firefly…) puis intégration dans le jeu HTML.

## Mode d'emploi

1. **Joint toujours une image de référence** : `homme barman shake un cocktail __CHARTE GRAPHIQUE_.png` (héros) ou `femme barwoman sert un cocktail___CHARTE GRAPHIQUE.png` (barwoman). Ajoute la phrase « même personnage que l'image jointe ».
2. **Colle le BLOC STYLE** ci-dessous au début de chaque prompt, puis le texte spécifique.
3. **Une image par génération.** Pour une série de poses, génère d'abord A1, puis joins A1 comme référence pour A2, A3, etc. (cohérence du personnage).
4. **Fond blanc uni et pur** sur tous les sprites : c'est ce qui permet mon détourage automatique. Pas de damier, pas de dégradé, pas d'ombre au sol.
5. Renvoie-moi les fichiers dans le chat : je les détoure, les compresse et les intègre en base64 dans le HTML.

## BLOC STYLE (à coller avant chaque prompt)

```
Illustration style manga / anime, cel-shading, aplats de couleur nets, contour noir épais et continu, petit liseré blanc autour du personnage (effet sticker). Palette : noir #14110F, or #C9A227, or clair #E3C766, blanc, plus tons chair et gris. Aucun texte, aucune lettre, aucun logo, aucune marque réelle. Pas de flou, pas de photo, pas de 3D réaliste.
```

## BLOC PERSONNAGE HÉROS (à coller pour les images A1 à A6 et G1, G2)

```
Même personnage que l'image jointe : jeune barman, cheveux noirs courts et en bataille, yeux marron, air déterminé. Chemise blanche aux manches retroussées, gilet noir avec liserés et boutons dorés, cravate noire. Corps entier visible de la tête aux chaussures (chaussures de ville noires), proportions manga réalistes, vu de profil trois-quarts tourné vers la droite.
```

## BLOC NÉGATIF (à ajouter si l'outil le permet)

```
texte, lettres, filigrane, logo, marque, damier de transparence, ombre portée au sol, fond décoré, flou, mains déformées, doigts en trop, personnage coupé
```

---

## A. Le héros : barman en pied (6 poses, 7 images)

Format : carré 1:1, 1024 × 1024 px minimum, **fond blanc uni**, personnage centré avec de la marge.

**A1 — Garde (immobile)**
> [STYLE] [PERSONNAGE HÉROS] Pose d'attente de beat'em up : jambes légèrement écartées, genoux fléchis, deux poings fermés levés devant lui, petit sourire en coin. Fond blanc uni.

**A2a — Marche, image 1**
> [STYLE] [PERSONNAGE HÉROS] Cycle de marche, première image : jambe droite devant, jambe gauche derrière, bras opposés en balancier, poings mi-fermés, buste légèrement penché en avant. Fond blanc uni.

**A2b — Marche, image 2**
> [STYLE] [PERSONNAGE HÉROS] Cycle de marche, deuxième image (inverse de la précédente) : jambe gauche devant, jambe droite derrière, bras opposés en balancier. Même taille, même position au centre de l'image. Fond blanc uni.

**A3 — Coup de poing**
> [STYLE] [PERSONNAGE HÉROS] Coup de poing droit à fond, bras tendu vers la droite à hauteur d'épaule, poing serré au premier plan, corps en fente avant, expression concentrée, traits de vitesse dorés derrière le poing. Fond blanc uni.

**A4 — Touché (dégât)**
> [STYLE] [PERSONNAGE HÉROS] Le barman encaisse un coup : buste projeté en arrière, yeux mi-clos, grimace de douleur, une main devant lui, petites étoiles dorées autour de la tête. Fond blanc uni.

**A5 — Victoire**
> [STYLE] [PERSONNAGE HÉROS] Pose de victoire : un bras levé vers le ciel, poing serré, grand sourire confiant, l'autre main sur la hanche, étincelles dorées autour de lui. Fond blanc uni.

**A6 — K.O. (fin de partie perdue)**
> [STYLE] [PERSONNAGE HÉROS] Le barman est assis par terre, dos contre le sol, épuisé, cravate desserrée, yeux en spirales, petits nuages de fatigue au-dessus de la tête, mais l'air comique et non dramatique. Fond blanc uni.

---

## B. L'ennemi : le « verre-fantôme » (3 images)

Il porte une affirmation à valider : il doit avoir **la même mine narquoise** qu'elle soit vraie ou fausse (aucun indice visuel).

Format : carré 1:1, 1024 × 1024 px, **fond blanc uni**.

**B1 — Marche, image 1**
> [STYLE] Petit personnage-mascotte : un verre à shot transparent à bord épais, rempli à moitié d'un liquide doré (#E3C766), avec un visage narquois (yeux plissés, sourcils inclinés, sourire en coin), deux petits bras et deux petites jambes noires avec des chaussures blanches rondes. Vu de profil trois-quarts vers la gauche, en train de marcher, jambe gauche devant. Corps entier, fond blanc uni.

**B2 — Marche, image 2**
> [STYLE] Même personnage-mascotte que l'image jointe (verre à shot narquois), même taille, même position au centre, deuxième image du cycle de marche : jambe droite devant, bras opposés. Fond blanc uni.

**B3 — Touché**
> [STYLE] Même personnage-mascotte que l'image jointe (verre à shot narquois) frappé de plein fouet : le verre se fissure, éclats de verre et gouttes dorées qui giclent, yeux en croix, expression comique. Fond blanc uni.

---

## C. Le boss : « La Colonne Infernale » (4 images)

Un alambic à trois colonnes (patent still) vivant. Rappel métier : trois colonnes de hauteurs différentes reliées par des tuyaux.

Format : 4:3 ou 1:1, 1536 × 1152 px minimum, **fond blanc uni**.

**C1 — Menace (immobile)**
> [STYLE] Boss de jeu vidéo : un alambic industriel à trois colonnes verticales de hauteurs différentes (la colonne centrale est la plus haute), en cuivre doré et or (#C9A227, #E3C766), reliées par des tuyaux noirs épais, avec rivets et anneaux horizontaux. Sur la colonne centrale, un visage en colère : gros yeux blancs, sourcils épais en V, bouche en grimace. De la vapeur blanche s'échappe du sommet des colonnes. Vue de face, corps entier, fond blanc uni.

**C2 — Attaque**
> [STYLE] Même boss que l'image jointe (alambic à trois colonnes avec visage en colère), pose d'attaque : les deux colonnes latérales penchées en avant comme des bras, la colonne centrale rugit la bouche grande ouverte, de grosses bouffées de vapeur et des étincelles dorées. Fond blanc uni.

**C3 — Touché**
> [STYLE] Même boss que l'image jointe, touché par un coup : colonnes penchées en arrière, visage grimaçant les yeux fermés, fissures claires sur le cuivre, petites étoiles autour. Fond blanc uni.

**C4 — Vaincu**
> [STYLE] Même boss que l'image jointe, vaincu : les trois colonnes affaissées et tordues, yeux en spirales, légère fumée grise qui s'élève, un petit drapeau blanc planté sur la colonne centrale (humour). Fond blanc uni.

---

## D. Les verres de réponse (2 images)

Utilisés pour la « porte du bar » et le boss : le joueur frappe le bon verre.

Format : carré 1:1, 1024 × 1024 px, **fond blanc uni**.

**D1 — Verre neutre**
> [STYLE] Un verre tumbler transparent posé de face, bord épais, rempli à moitié d'un liquide doré clair (#E3C766), reflets blancs nets, sans visage. Fond blanc uni.

**D2 — Verre « bonne réponse »**
> [STYLE] Le même verre tumbler que l'image jointe, mais rayonnant : liquide or intense (#C9A227), halo doré, petites étoiles et étincelles autour, sans visage. Fond blanc uni.

---

## E. Les décors (4 images)

Ici **pas de fond blanc** : ce sont les décors. Je les assemble en bandes qui défilent ; demande des bords gauche et droit très simples pour que je fasse le raccord.

**E1 — Ciel et skyline lointaine**
Format 16:9, 1920 × 1080 px.
> [STYLE] Décor de jeu vidéo en vue de face : ciel nocturne dégradé du noir #14110F en haut à l'ambre doré près de l'horizon, grande lune dorée, silhouettes de petits immeubles de ville sombres sur toute la largeur avec quelques fenêtres allumées en or. Aucun personnage, aucun texte. Bords gauche et droit calmes, sans élément unique remarquable.

**E2 — Façades de bars**
Format 16:9, 1920 × 1080 px, partie basse uniquement occupée.
> [STYLE] Rangée de façades de bars de nuit vue de face, en continu : murs bruns très sombres, bordure dorée en haut des toits, grandes fenêtres éclairées en or, portes noires à encadrement doré, enseignes néon en or **sans aucune lettre** (formes simples : verre à cocktail, étoile, ruban). Fond uni noir au-dessus des bâtiments. Aucun personnage. Bords gauche et droit calmes.

**E3 — Trottoir**
Format 16:9, 1920 × 540 px.
> [STYLE] Sol de trottoir vu de face légèrement en perspective : grandes dalles sombres avec joints dorés très fins, bordure de trottoir dorée en haut. Aucun objet, aucun personnage. Motif régulier qui se répète bien à gauche et à droite.

**E4 — Porte du bar (écran des quiz éclair)**
Format 3:4, 1024 × 1365 px, fond blanc uni.
> [STYLE] Grande porte de bar de luxe vue de face : double battant noir, grand encadrement doré, poignées dorées, petit auvent, lumière chaude dorée qui filtre sous la porte. Sans texte ni enseigne lisible. Fond blanc uni.

---

## F. Intro du jeu (1 image)

Format 16:9, 1920 × 1080 px. Le titre et le logo seront ajoutés par code.

> [STYLE] Affiche d'ouverture de jeu vidéo : à gauche, le barman de l'image jointe (cheveux noirs, gilet noir et or) en pose de combat, poing serré ; à droite, la barwoman de la seconde image jointe, même style, en pose de défi, un shaker à la main. Entre eux, un grand éclair doré vertical qui les sépare. Fond de bar de luxe noir et or avec lustres et bouteilles floues en arrière-plan. Composition symétrique, un grand espace libre au centre-haut pour le titre. Aucun texte.

---

## G. Écrans de fin (2 images)

Format 16:9, 1920 × 1080 px, **fond noir uni #14110F** (pas de blanc) : je les place derrière les résultats.

**G1 — Service réussi**
> [STYLE] [PERSONNAGE HÉROS] Le barman au centre, bras levé en victoire, grand sourire, pluie d'étincelles et de confettis dorés autour de lui, halo doré derrière. Fond noir uni #14110F. Grand espace vide sur la droite pour afficher des résultats.

**G2 — À retravailler**
> [STYLE] [PERSONNAGE HÉROS] Le barman assis sur un tabouret de bar, coude sur le comptoir, tête dans la main, regard fatigué mais confiant, petite goutte de sueur comique ; derrière lui, un store de bar à moitié baissé. Fond noir uni #14110F. Grand espace vide sur la droite pour afficher des résultats.

---

## Récapitulatif

| Code | Image | Nb | Fond |
|---|---|---|---|
| A | Héros en pied (garde, marche ×2, coup, touché, victoire, K.O.) | 7 | blanc uni |
| B | Verre-fantôme (marche ×2, touché) | 3 | blanc uni |
| C | Boss Colonne Infernale (menace, attaque, touché, vaincu) | 4 | blanc uni |
| D | Verres de réponse (neutre, bonne réponse) | 2 | blanc uni |
| E | Décors (ciel, façades, trottoir, porte) | 4 | décor (E4 : blanc uni) |
| F | Affiche d'intro | 1 | décor |
| G | Écrans de fin (réussi, à retravailler) | 2 | noir uni |
| | **Total** | **23** | |

**Priorité si tu veux aller vite :** A1, A2a, A2b, A3, A4, puis C1, puis F. Le reste peut rester dessiné en code.

**Vérifications avant de me les renvoyer :** même visage et mêmes vêtements sur toutes les poses de A, aucun texte parasite, fond vraiment blanc (pas gris ni damier), personnage entier dans le cadre.
