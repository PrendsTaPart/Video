// Repères partagés (sans DOM) : utilisés par scenes.js et par post.py (via node) pour incruster les vidéos de démonstration.
(function (g) {
  const C = g.CFG, P = C.P;
  const w = (k, after = 0) => { const x = C.words.find(v => v[1] >= after && v[0].toLowerCase().includes(k.toLowerCase())); return x ? x[1] : after; };
  const T = {
    intro: 3.6, p: P,
    fiches: w('fiches', P[0]), modeles: w('modèles', P[0]), boite: w('boîte', P[0]), autres: w('autres', P[0]), contrats: w('contrats', P[0]), campagnes: w('campagnes', P[0]),
    aucune: w('aucune', P[0]), voyons: w('voyons', P[0]),
    n8n: w('n8n', P[1]), clic: w('clic', P[1]), doublon: w('doublon', P[1]), origine: w('origine', P[1]),
    huit: w('huit', P[2]), segments: w('segments', P[2]), signe: w('signe', P[2]), facture: w('facture', P[2]),
    o135: w('135', P[3]), commercial: w('commercial', P[3]), claude: w('claude', P[3]), droits: w('droits', P[3]), donnees: w('données', P[3]),
    vocal: w('vocal', P[4]), twilio: w('twilio', P[4]), appelle: w('appelle', P[4]), annonce: w('annonce', P[4]), rdv: w('rendez-vous', P[4]), transcription: w('transcription', P[4]), importes: w('importés', P[4]),
    visuel: w('visuel', P[5]), prospecter: w('prospecter', P[5]), appeler: w('appeler', P[5]), avancer: w('avancer', P[5]), campagne: w('campagne', P[5]),
    statique: w('statique', P[6]), complete: w('complète', P[6]), production: w('production', P[6]), merci: w('merci', P[6]),
  };
  T.outro = T.merci - 0.3;
  g.T = T;
  // [fichier, début, fin, point de départ dans le fichier, vitesse]
  g.CLIPS = [
    ['siret.mp4', P[1], P[2], 0.8, 1.15],
    ['agenda.mp4', T.rdv - 0.2, T.transcription - 0.2, 2, 1],
    ['wf-creer.mp4', P[5], T.prospecter - 0.2, 8, 1.4],
    ['dashboard.mp4', P[6], T.outro, 2, 1],
  ];
})(typeof window !== 'undefined' ? window : globalThis);
