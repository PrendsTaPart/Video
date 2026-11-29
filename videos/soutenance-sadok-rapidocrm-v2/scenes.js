// Soutenance RapidoCRM (Sadok) — v2, script de Michael. Tout dépend du temps t : render(t).
// Les vidéos de démonstration (Drive) sont incrustées ensuite par post.py dans la zone #stage (window.CLIPS, clips.js).
const C = window.CFG, T = window.T, P = T.p;
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const eo = x => 1 - Math.pow(1 - x, 3);
const $ = s => document.querySelector(s);
const CH = [[0, '', ''], [P[0], '00', 'RapidoCRM <em>avant le stage</em>'], [P[1], '01', 'Prospecter et <em>enregistrer</em>'], [P[2], '02', 'Pipeline, devis et <em>facture</em>'],
  [P[3], '03', 'Piloter le CRM par l\'<em>IA</em>'], [P[4], '04', 'L\'agent <em>vocal</em>'], [P[5], '05', 'Automatiser avec un <em>workflow</em>'], [P[6], 'Fin', 'Une plateforme <em>complète</em>']];
const URL = [[0, 'app.rapidocrm · version de novembre 2025'], [T.voyons, 'app.rapidocrm · 2026'], [P[1], 'app.rapidocrm · prospection'], [P[2], 'app.rapidocrm · pipeline'],
  [T.segments, 'app.rapidocrm · segmentation'], [T.signe, 'lien signé · devis du client'], [T.facture, 'app.rapidocrm · facture'], [P[3], 'Claude · connecté au serveur MCP RapidoCRM'],
  [P[4], 'app.rapidocrm · agent vocal'], [T.rdv, 'app.rapidocrm · agenda'], [T.transcription, 'app.rapidocrm · historique des appels'], [P[5], 'app.rapidocrm · workflows'], [P[6], 'app.rapidocrm · tableau de bord']];

const stage = $('#stage'), side = $('#side');
const L = [], S = [], CALLS = [];
const lay = (t0, t1, html) => { const e = document.createElement('div'); e.className = 'lay'; e.innerHTML = html; stage.appendChild(e); L.push([e, t0, t1]); return e; };
const at = (el, t0, t1 = 1e9, fx = 'up') => { S.push([el, t0, t1, fx]); return el; };
const call = (t0, t1, html, cls = '') => { const e = document.createElement('div'); e.className = 'call ' + cls; e.innerHTML = html; side.appendChild(e); CALLS.push([e, t0, t1]); return at(e, t0, t1, 'left'); };
const img = (src, tag = '', tcls = '') => `<div class="img"><img src="a/${src}" data-kb="1"></div>${tag ? `<div class="tag ${tcls}" style="left:24px;top:20px">${tag}</div>` : ''}`;

// ── 0. Avant le stage (écrans réels de la version du 6 novembre 2025, dernière avant mars 2026)
lay(P[0], T.fiches, img('old-dashboard.png', 'Version d\'origine · novembre 2025'));
lay(T.fiches, T.modeles, img('old-clients.png', '✓ fonctionnait', 'ok'));
lay(T.modeles, T.boite, img('old-templates.png', '✓ fonctionnait', 'ok'));
lay(T.boite, T.autres, img('old-boite.png', '✓ fonctionnait', 'ok'));
lay(T.autres, T.contrats, img('old-facturation.png', 'écran sans logique derrière', 'warn'));
lay(T.contrats, T.campagnes, img('old-contrat.png', 'écran sans logique derrière', 'warn'));
lay(T.campagnes, T.aucune, img('old-jeux.png', 'écran sans logique derrière', 'warn'));
lay(T.aucune, T.voyons, `<div class="phone" style="flex-direction:column;gap:18px"><div class="big" style="font-size:150px">0</div><div style="font-size:40px;font-weight:800">intelligence artificielle</div><div style="font-size:24px;color:#9aa6c8">ni MCP, ni agent vocal, ni automatisation</div></div>`);
lay(T.voyons, P[1], `<div class="phone" style="flex-direction:column;gap:22px"><img src="a/rapidocrm.png" style="height:120px"><div style="font-size:54px;font-weight:900">RapidoCRM <span style="color:#22c3a6">aujourd'hui</span></div><div style="font-size:26px;color:#9aa6c8">Le parcours d'un prospect, de la découverte à l'automatisation</div></div>`);
call(P[0], P[1], '<b>MARS 2026</b>Arrivée en stage chez BraindCode', 'hot');
const ok = call(T.fiches, P[1], '<b>FONCTIONNAIT</b><div id="f1">✓ Fiches clients</div><div id="f2">✓ Modèles de courriels</div><div id="f3">✓ Boîte de messagerie</div>');
at($('#f2'), T.modeles, P[1]); at($('#f3'), T.boite, P[1]);
call(T.autres, P[1], '<b>SANS RIEN DERRIÈRE</b><div id="g1">✗ Devis</div><div id="g2">✗ Contrats</div><div id="g3">✗ Campagnes</div>');
at($('#g2'), T.contrats, P[1]); at($('#g3'), T.campagnes, P[1]);
call(T.aucune, P[1], '<b>INTELLIGENCE ARTIFICIELLE</b><div class="big">0</div>', 'hot');

// ── 1. Prospecter (vidéo de démonstration SIRET incrustée)
call(P[1] + .3, P[2], '<b>PROSPECTION</b><div class="big">3 <small>modes de recherche</small></div>', 'hot');
call(P[1] + .8, P[2], '<b>LES 3 MODES</b><div>① Spécialité + ville</div><div>② Code NAF</div><div>③ Numéro SIRET</div>');
call(T.n8n, P[2], '<b>EN COULISSE</b>Workflows n8n → Google Places + API Recherche d\'entreprises');
call(T.clic, P[2], '<b>UN CLIC</b>Le prospect devient une fiche entreprise');
call(T.doublon, P[2], '<b>CONTRÔLE</b>Sans doublon · origine tracée', 'hot');

// ── 2. Pipeline, segments, devis signé, facture (écrans réels)
lay(P[2], T.segments, img('pipeline.png', 'Pipeline · 8 étapes'));
lay(T.segments, T.signe, img('segments.png', 'Segments → campagnes'));
lay(T.signe, T.facture, img('devis-public.png', 'Signature en ligne · lien signé'));
lay(T.facture, P[3], img('facture.png', 'Facture générée automatiquement', 'ok'));
call(P[2] + .3, P[3], '<b>PIPELINE</b><div class="big">8 <small>étapes, entrée automatique</small></div>', 'hot');
call(T.segments, P[3], '<b>SEGMENTS</b>Ils alimentent les campagnes');
call(T.signe, P[3], '<b>DEVIS</b>Signé en ligne par le client');
call(T.facture, P[3], '<b>FACTURE</b>Générée automatiquement', 'hot');

// ── 3. IA : serveur MCP
lay(P[3], T.commercial, img('claude-mcp.png', 'Capture réelle · Claude ↔ RapidoCRM'));
lay(T.commercial, T.droits, `<div class="chat"><div class="head"><img src="a/claude.webp"> · connecté à RapidoCRM</div>
 <div class="msg"><span id="q2"></span><span class="cur"></span></div><div id="tl"><span class="tool">rapidocrm · get_entreprise</span><span class="tool">rapidocrm · create_task</span></div>
 <div class="ans" id="a2">✓ Fiche ouverte et tâche créée : <b>rappeler l'agence jeudi</b>. Visible tout de suite dans RapidoCRM.</div></div>`);
const typ = (el, txt, t0, cps = 30) => { el.dataset.txt = txt; el.dataset.t0 = t0; el.dataset.cps = cps; return el; };
typ($('#q2'), 'Ouvre la fiche de l\'agence et crée une tâche pour la rappeler jeudi.', T.commercial + .2);
at($('#tl'), T.commercial + 2.4, T.droits); at($('#a2'), T.commercial + 3.2, T.droits);
lay(T.droits, P[4], img('arch.png', 'Architecture · serveur MCP'));
call(T.o135, P[4], '<b>SERVEUR MCP</b><div class="big" id="n135">0 <small>outils</small></div>', 'hot');
call(T.commercial, P[4], '<b>LANGAGE NATUREL</b>Le commercial demande, Claude agit dans le CRM');
call(T.droits, P[4], '<b>SÉCURITÉ</b>Droits de l\'utilisateur · données de son entreprise uniquement', 'hot');

// ── 4. Agent vocal
lay(P[4], T.appelle, img('agent-vocal.png', 'Configuration de l\'agent vocal'));
lay(T.appelle, T.rdv - .2, `<div class="phone"><div class="ph"><div class="av">🤖</div><div style="font-size:24px;font-weight:800">Agent vocal</div><div class="wave">${'<i></i>'.repeat(14)}</div><div style="font-size:18px;color:#9aa6c8">appel en cours</div></div>
 <div class="steps"><div class="st" id="s1">📢 « Je suis un assistant IA »</div><div class="st" id="s2">🏢 Au nom de l'entreprise</div><div class="st" id="s3">📅 Propose un rendez-vous</div></div></div>`);
const sOn = [['#s1', T.annonce], ['#s2', T.appelle + .6], ['#s3', T.rdv - 1.2]];
lay(T.transcription - .2, (T.transcription + P[5]) / 2, img('appels.png', 'Historique des appels'));
lay((T.transcription + P[5]) / 2, P[5], img('appels-transcript.png', 'Transcription et résumé', 'ok'));
call(T.vocal, P[5], '<b>AGENT VOCAL</b>Twilio + ElevenLabs', 'hot');
call(T.appelle, P[5], '<b>TRANSPARENCE</b>Appelle au nom de l\'entreprise et s\'annonce comme une IA');
call(T.rdv, P[5], '<b>AGENDA</b>Le rendez-vous convenu y est ajouté', 'hot');
call(T.transcription, P[5], '<b>DANS LE CRM</b>Transcription + résumé importés');

// ── 5. Workflow
const wf = lay(T.prospecter - .2, P[6], img('workflow.png') + `<div class="tag" style="left:24px;top:20px">Moteur de workflows visuel · sans code</div><div class="chain">${['🔎 Prospecter', '📞 Appeler', '📊 Pipeline', '📣 Campagne'].map((n, i) => `${i ? '<span class="arrow">→</span>' : ''}<div class="node" data-n="${i}">${n}</div>`).join('')}</div>`);
const nodesT = [T.prospecter, T.appeler, T.avancer, T.campagne];
[...wf.querySelectorAll('.node')].forEach((e, i) => at(e, nodesT[i] - .1, P[6]));
[...wf.querySelectorAll('.arrow')].forEach((e, i) => at(e, nodesT[i + 1] - .3, P[6]));
call(P[5] + .2, P[6], '<b>AUTOMATISATION</b>Tout le parcours, sans écrire de code', 'hot');
call(T.prospecter, P[6], '<b>ENCHAÎNEMENT</b>Prospecter → appeler → pipeline → campagne');

// ── Conclusion
call(T.statique, T.outro, '<b>AVANT</b>Un outil statique');
call(T.complete, T.outro, '<b>AUJOURD\'HUI</b>Une plateforme complète, augmentée par l\'IA', 'hot');
call(T.production, T.outro, '<b>STATUT</b>✓ En production');

window.thumb = () => render(T.o135 + 1.5);
function render(t) {
  const intro = t < T.intro, outro = t >= T.outro;
  $('#intro').style.display = intro ? 'flex' : 'none';
  $('#outro').style.display = outro ? 'flex' : 'none';
  $('#main').style.display = intro || outro ? 'none' : 'block';
  if (intro) { $('#intro').style.opacity = 1 - cl((t - (T.intro - .4)) / .4); [...$('#intro').children].forEach((e, i) => { const p = eo(cl((t - .2 - i * .25) / .5)); e.style.opacity = p; e.style.transform = `translateY(${(1 - p) * 40}px)`; }); }
  if (outro) { [...$('#outro').children].forEach((e, i) => { const p = eo(cl((t - T.outro - .2 - i * .3) / .5)); e.style.opacity = p; e.style.transform = `translateY(${(1 - p) * 40}px)`; }); }
  const ch = [...CH].reverse().find(c => t >= c[0]);
  $('#chip').textContent = ch[1] || '00'; $('#ttl').innerHTML = ch[2] || CH[1][2];
  $('#url').textContent = [...URL].reverse().find(u => t >= u[0])[1];
  for (const [e, a, b] of L) { const on = t >= a && t < b; e.style.display = on ? 'block' : 'none'; if (on) { e.style.opacity = cl((t - a) / .3) * (1 - cl((t - (b - .2)) / .2)); const im = e.querySelector('[data-kb]'); if (im) im.style.transform = `scale(${1 + .05 * cl((t - a) / Math.max(b - a, .1))})`; } }
  for (const [e, a, b, fx] of S) {
    const p = eo(cl((t - a) / .45)), q = 1 - cl((t - (b - .25)) / .25);
    e.style.opacity = Math.min(p, q);
    e.style.transform = fx === 'left' ? `translateX(${(1 - p) * 60}px)` : `translateY(${(1 - p) * 30}px)`;
  }
  // encarts de droite : on garde les plus récents si la colonne déborde
  const vis = CALLS.filter(([e, a, b]) => t >= a && t < b);
  CALLS.forEach(([e]) => e.style.display = 'none');
  let y = 0; const shown = [];
  for (const c of vis.slice().reverse()) { c[0].style.display = 'block'; const h = c[0].offsetHeight; if (y + h > 812) { c[0].style.display = 'none'; continue; } y += h + 14; shown.unshift(c); }
  y = 0; for (const [e] of shown) { e.style.top = y + 'px'; y += e.offsetHeight + 14; }
  document.querySelectorAll('[data-txt]').forEach(e => { const n = Math.floor(cl(t - e.dataset.t0, 0, 99) * e.dataset.cps); e.textContent = e.dataset.txt.slice(0, n); });
  const cnt = (id, v, t0) => { const e = $(id); if (e) e.firstChild.textContent = Math.round(v * eo(cl((t - t0) / 1.2))) + ' '; };
  cnt('#n135', 135, T.o135);
  document.querySelectorAll('.wave i').forEach((e, i) => e.style.height = (16 + 60 * Math.abs(Math.sin(t * 7 + i * .8))) + 'px');
  sOn.forEach(([s, a]) => $(s).classList.toggle('on', t >= a));
  const ln = C.lines.find(l => t >= l.t0 - .1 && t < l.t1 + .4);
  if (!ln) $('#sub').innerHTML = '';
  else { const li = C.lines.indexOf(ln); $('#sub').innerHTML = C.words.filter(v => v[2] === li).map(v => t >= v[1] ? `<u>${v[0]}</u>` : `<i>${v[0]}</i>`).join(' '); }
  document.querySelectorAll('#prog i').forEach((e, k) => { const a = CH[k + 1][0], b = (CH[k + 2] || [T.outro])[0]; e.style.width = 100 * cl((t - a) / (b - a)) + '%'; });
}
render(0);
