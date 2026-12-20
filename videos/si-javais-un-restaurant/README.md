# Si j'avais un restaurant… (15 reels FoodEatUp)

Série verticale 1080×1920, 29–33 s, voix ElevenLabs Noé (`eleven_v4`), visuels faits en code
(vraies icônes et vraies captures des applis FoodEatUp, aucun plan Higgsfield).

- `scripts.json` : texte affiché (`texte`) et texte lu (`voix`) des 15 épisodes.
- `gen.py` : écrit `index.html` + `spec.json` de chaque épisode (scènes repérées sur les phrases).
- `fe.css` / `fe.js` : charte et bibliothèque de scènes (vitrine, tuiles, téléphone, chaîne, boucle, CTA)
  au-dessus de `../_moteur/kit.js`.

Reconstruire un épisode :

```
python3 gen.py
python3 ../_moteur/tr.py NN-slug          # words.json (faster-whisper)
python3 ../_moteur/mk.py NN-slug          # cfg.js + vo.wav
cd ../_moteur && node render.js ../si-javais-un-restaurant/NN-slug 30
cd ../si-javais-un-restaurant && python3 ../_moteur/fin.py NN-slug si-javais-un-restaurant-NN-slug
```
