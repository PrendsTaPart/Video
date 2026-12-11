# Épisode 62 — Je fais travailler Claude quand je dors

Récit : Claude a construit l'application FoodEatUp Prospection pendant une nuit (sessions planifiées), dépôt
`PrendsTaPart/App-flutter-foodeatup-prospection-`, branche `claude/awesome-cori-o6uxz2`.

Faits vérifiés (dans le code de l'application) :
- Chercher des entreprises autour du restaurant : écran « Chercher », outil `search_prospects`.
- Pipeline en colonnes : outils `list_event_leads`, `move_event_lead`.
- WhatsApp, proposition, acompte : écrans Messages, fiche (proposition), lien de paiement (`send_whatsapp_message`, `send_event_proposal`, `create_payment_link`).
- « Rien ne part sans ton accord » : chaque envoi demande une confirmation dans l'app et passe par `confirm:true` côté serveur.

Images : vraies captures de l'application avec des données FICTIVES (« Atelier Durand », « Cabinet Lefèvre & Associés »).
Chef : illustration existante du dépôt (`foodeatup-equipe-9x16/public/chef-claude-assistant.png`). Aucune vidéo générée.
Voix : ElevenLabs, Adam `TGAegA0zNRi8I6nUdq3i`, modèle `eleven_v4`, une prise, 250 crédits (≈ 0,05 $), accord de Michael du 11/12/2026.
Montage : `mk.py` (PIL + ffmpeg).
Aucun chiffre annoncé. L'app n'est pas encore sur Google Play : ne pas l'écrire dans le post.
