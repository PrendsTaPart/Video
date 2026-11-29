# Soutenance RapidoCRM (Sadok) — v2, script de Michael (3 min max)

Reprise de `videos/soutenance-sadok-rapidocrm` (v1) avec le nouveau script : introduction « RapidoCRM avant le stage », prospection, pipeline + devis
signé + facture, IA (serveur MCP, 135 outils), agent vocal, workflows, conclusion « en production ».

## État
- **Voix : à générer.** ElevenLabs a refusé la génération le 29/11/2026 (« Your subscription has a failed or incomplete payment ») — aucun crédit débité.
  Voix prévue : **Noé - Content Creator** (`7pDdnNI6PhXmAp0pXFZm`, eleven_v4, une prise), la même que la v1. Texte : `script.txt` (environ 1 600 crédits).
- En attendant : `soutenance-rapidocrm-v2-sans-voix.mp4` = montage complet avec **minutage estimé**, sous-titres mot à mot à l'écran, musique seule.

## Finaliser avec la voix (5 commandes)
```bash
# 1. déposer la voix dans voix/voix.mp3 (ElevenLabs, ou la propre voix de Sadok enregistrée sur script.txt)
# 2. transcription mot à mot (horodatage) :
(cd voix && npx -y hyperframes transcribe voix.mp3 --model small --language fr)   # → voix/transcript.json ([{text,start,end}])
python3 mkcfg.py voix/transcript.json        # minutage réel : toutes les scènes et incrustations suivent la voix
node render.js "$PWD" 30                     # images (render.js : moteur videos/_moteur, 1920×1080)
python3 post.py <dossier des vidéos Drive> musique.mp3   # → soutenance-rapidocrm-v2.mp4 + sous-titres .srt
```

## Écrans utilisés (données fictives)
| Fichier | Origine |
|---|---|
| `a/old-*.png` | **Vraie version d'origine** : RapidoCRM au commit `7e36049` du 6 novembre 2025 (dernier état avant l'arrivée de Sadok en mars 2026), lancée en local |
| `a/pipeline.png`, `segments.png`, `devis-public.png` (lien signé), `facture.png`, `agent-vocal.png`, `appels.png`, `agenda.png`, `workflows.png` | RapidoCRM actuel, copie de démonstration (données fictives) |
| `a/claude-mcp.png`, `arch.png`, `appels-transcript.png`, `workflow.png` | Captures du rapport de stage (v1) |

## Vidéos de démonstration incrustées (Google Drive « RapidoCRM - Production Vidéos »)
`siret.mp4` (1ViLHeUSDSgohkrN0I5Si2WiK3pF5mrpq) · `agenda.mp4` (1ZtByDdc45agZs6OA6w6gVXJKuflb3zTu) · `wf-creer.mp4` (1yhbBHCIuFGFq3fBPaBGZojvbut5zO5j8) ·
`dashboard.mp4` (1fqV-ErrKuJFO65H9hygyESBzsqgUQV6L) — téléchargement : `https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t`

## Reconstitutions animées (signalées)
Échange avec Claude (demande + outils `get_entreprise` / `create_task`), déroulé d'un appel de l'agent vocal, chaîne du workflow.
