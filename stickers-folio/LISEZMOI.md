# Stickers animés Folio pour Discord

Six stickers en deux formats, au même mouvement (corps qui rebondit et se penche, feuilles souples, visage et antenne qui suivent avec un léger retard).

- `lottie/` : **format conseillé** (serveur partenaire). JSON vectoriel 320 × 320, net à toutes les tailles, 130 à 330 Ko. Vérifié avec lottie-web et rlottie, les deux moteurs utilisés pour afficher les Lottie.
- `apng/` : PNG animés 320 × 320, 190 à 330 Ko.
- `gif/` : **à utiliser depuis un iPhone** (iOS aplatit les APNG enregistrés dans Photos). GIF 320 × 320, 200 à 340 Ko, transparence nette (sans demi-teintes sur les bords).

Limites Discord respectées : 512 Ko maximum, 5 secondes maximum (les boucles font 2 à 3 s).

| Sticker | Animation | Nom proposé | Emoji | Description (texte alternatif) |
|---|---|---|---|---|
| bonjour | Coucou de la main, se balance | folio_bonjour | 👋 | Folio fait coucou |
| clin_doeil | Prend son élan, se penche, clin d'œil | folio_clin_doeil | 😉 | Folio fait un clin d'œil |
| fete | Saute sous les confettis | folio_fete | 🎉 | Folio fait la fête sous les confettis |
| merci | Se dandine, cœur qui bat dans la bulle | folio_merci | 💚 | Folio dit merci avec un cœur |
| soutien | Se balance doucement, cœur qui bat | folio_soutien | 🤗 | Folio tient un cœur pour soutenir |
| pause | Respire lentement, les « z » flottent | folio_pause | 😴 | Folio fait une pause |

## Ajout sur le serveur
Paramètres du serveur > Stickers > Importer (ordinateur ou navigateur, un par un). Permission « Créer des expressions ». Nom (2 à 30 caractères) et emoji obligatoires, description conseillée. Niveau 2 : 30 emplacements.

## Régénérer
- `source/generer_stickers.py <dossier svg du pack> <sortie> [noms]` : APNG (Python, Pillow, cairosvg).
- `source/exporter_lottie.py <dossier svg du pack> <sortie> [noms]` : Lottie (à placer à côté de generer_stickers.py, renommé gen2.py).
