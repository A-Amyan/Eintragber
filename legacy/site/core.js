/* Eintragbar — shared data layer for the four audience pages.
   Loads dataset.json (built from 281 extracted German wheel approval documents),
   inflates the interned string pools, and exposes query + costing helpers. */
(function (global) {
  'use strict';

  var EB = {};
  var D = null, P = null;

  /* ---------------------------------------------------------- pool access */
  function str(i) { return (i === undefined || i < 0) ? '' : P.str[i]; }
  function list(i) { return (i === undefined || i < 0) ? [] : P.list[i]; }
  function codes(i) { return (i === undefined || i < 0) ? [] : P.codes[i]; }

  EB.str = str; EB.list = list; EB.codes = codes;

  /* Row accessors — rows stay compact in memory, read through these. */
  EB.row = {
    doc:    function (r) { return D.docs[r.d]; },
    makes:  function (r) { return list(r.mk); },
    model:  function (r) { return str(r.mo); },
    chassis:function (r) { return list(r.ch); },
    approvals: function (r) { return list(r.ta); },
    tyre:   function (r) { return str(r.ty); },
    codes:  function (r) { return codes(r.c); },
    kinds:  function (r) { return list(r.k); },
    quals:  function (r) { return list(r.q); },
    excl:   function (r) { return list(r.qx); },
    only:   function (r) { return list(r.qo); },
    series: function (r) { return list(r.qs); },
    diff:   function (r) { return str(r.dc); },
    yearFrom: function (r) { return str(r.yf); },
    yearTo:   function (r) { return str(r.yt); },
    extFrom:  function (r) { return str(r.ef); },
    extTo:    function (r) { return str(r.et); }
  };

  /* ---------------------------------------------------------- German strings
     The product is German-only. Condition texts are already German, quoted
     verbatim from the documents; everything the pages add is set here so the
     four audience pages speak with one vocabulary. Terms follow the documents
     themselves (Auflagen, Fahrzeugtyp, Verkaufsbezeichnung, Nacharbeit). */
  EB.DE = {
    /* the stamp on each ruling */
    stamp: ['OHNE AUFLAGEN', 'EINTRAGUNG', 'NACHARBEIT', 'AUSFÜHRUNG PRÜFEN', 'UNGEKLÄRT'],
    /* kurz genug für die runde Plakette, auch wenn die Condensed-Schrift
       noch nicht geladen ist und eine breitere Ersatzschrift einspringt */
    siegel: ['FREI', '§ 19 (3)', 'NACHARBEIT', 'PRÜFEN', 'OFFEN'],
    /* what the owner/workshop has to do */
    urteil: [
      { kurz: 'Keine Eintragung nötig',
        titel: 'Passt ohne Eintragung',
        text:  'Das Gutachten knüpft an diese Kombination keine Auflagen.' },
      { kurz: 'Eintragung erforderlich',
        titel: 'Passt — Abnahme und Eintragung erforderlich',
        text:  'Es gelten Auflagen, aber keine davon betrifft die Karosserie.' },
      { kurz: 'Nacharbeit erforderlich',
        titel: 'Passt erst nach Nacharbeit an der Karosserie',
        text:  'Radhaus oder Kotflügel müssen bearbeitet werden, bevor das Rad frei läuft.' },
      { kurz: 'Hängt von der Ausführung ab',
        titel: 'Zulässig — außer bei bestimmten Fahrzeugausführungen',
        text:  'Das Gutachten schließt einzelne Ausstattungen aus. COC-Papier prüfen.' },
      { kurz: 'Auflagen noch nicht erfasst',
        titel: 'Freigegeben, Auflagen aber noch nicht erfasst',
        text:  'Das Gutachten knüpft Auflagen an diese Zeile, deren Wortlaut hier noch ' +
               'nicht vorliegt. Nicht als auflagenfrei behandeln.' }
    ],
    /* the kind of work each code demands */
    art: {
      exclusion: 'Für bestimmte Ausführungen unzulässig',
      bodywork:  'Karosserie-Nacharbeit',
      brakes:    'Bremsenfreigang',
      tpms:      'Reifendruckkontrollsystem',
      hardware:  'Vorgeschriebene Teile',
      tyres:     'Reifenbeschränkung',
      stock:     'Serienzustand erforderlich',
      paperwork: 'Abnahme und Eintragung',
      info:      'Hinweis',
      unknown:   'Noch nicht erfasst'
    },
    artNote: {
      exclusion: 'Schließt das Rad an bestimmten Fahrzeugausführungen aus — Bremsengröße, ' +
                 'kleinste Serienradgröße, Motorisierung.',
      bodywork:  'Eingriff an der Karosserie: Kotflügel bördeln oder ausstellen, ' +
                 'Innenkotflügel nacharbeiten.',
      brakes:    'Freigang gegenüber einem bestimmten Bremssattel oder Scheibendurchmesser.',
      tpms:      'Das Reifendruckkontrollsystem muss neu bestückt oder angelernt werden.',
      hardware:  'Es sind bestimmte Zentrierringe, Schrauben, Muttern, Kappen, Ventile ' +
                 'oder Wuchtgewichte zu verwenden.',
      tyres:     'Beschränkt Reifenbauart, Geschwindigkeitsindex, Tragfähigkeit oder ' +
                 'Schneeketten.',
      stock:     'Das übrige Fahrzeug — Bremsen, Lenkung, Fahrwerk — muss dem ' +
                 'Serienstand entsprechen.',
      paperwork: 'Abnahme nach § 19 (3) StVZO und Eintragung in die Fahrzeugpapiere.',
      info:      'Hinweis im Gutachten ohne eigene Arbeitsposition.',
      unknown:   'Der Code steht auf der Fahrzeugzeile, seine Definitionsseite wurde aber ' +
                 'noch nicht ausgewertet. Vor der Preisangabe im Originalgutachten nachsehen.'
    },
    /* headline per group on a job sheet */
    aufgabe: {
      exclusion: 'Prüfen, ob das Fahrzeug zu den ausgeschlossenen Ausführungen gehört',
      bodywork:  'Am Radhaus muss gearbeitet werden',
      brakes:    'Bremssattel und Scheibendurchmesser prüfen',
      tpms:      'Reifendruckkontrollsystem bearbeiten',
      hardware:  'Die im Gutachten genannten Teile verwenden',
      tyres:     'Beschränkungen bei der Reifenwahl',
      stock:     'Übriges Fahrzeug im Serienzustand',
      paperwork: 'Abnahme und Eintragung',
      info:      'Hinweise im Gutachten',
      unknown:   'Auflagen, die hier noch nicht erfasst sind'
    },
    /* the rate card, in German */
    kosten: {
      inspection:  '§ 19 (3) Abnahme bei TÜV, DEKRA oder GTÜ',
      entry:       'Eintragung in die Fahrzeugpapiere (Zulassungsstelle)',
      fitting:     'Vier Räder montieren und wuchten',
      rings:       'Zentrierringe, Satz à vier',
      bolts:       'Schrauben oder Muttern in passender Länge',
      tpms_cal:    'Reifendruckkontrollsystem neu anlernen',
      tpms_sensor: 'Neue RDKS-Sensoren, Satz à vier',
      roll:        'Kotflügelkanten bördeln',
      pull:        'Kotflügel ausstellen und nacharbeiten',
      liner:       'Innenkotflügel kürzen oder neu setzen'
    },
    /* Public download page per wheel brand. Checked 14.10.2026: all four answer
       and are the manufacturer's own Gutachten page. Three of them build the
       lookup in the browser, so a plain fetch shows an empty form — that is the
       page working, not failing.
       VERIFY EACH URL BEFORE GOING LIVE — a link in a workshop's hand that 404s
       costs more credibility than no link at all. An empty string prints the
       citation without a link, which is the safe default. */
    quelle: {
      'DOTZ':             'https://www.dotz-wheels.com/tuev-certificate',
      'AEZ':              'https://www.aez-wheels.com/DE/tuev',
      'DEZENT':           'https://www.dezent-wheels.com/tuev-certificate',
      'OXIGIN / CARMANI': 'https://www.oxigin.de/gutachten/'
    }
  };

  /* The brand string comes from the harvest folder and may be spelled
     "OXIGIN / CARMANI", "Oxigin/Carmani" or with stray spaces. Looking it up
     literally left 334 of 414 annexes without a link while the URL sat in the
     table — so the lookup normalises, and falls back to the first segment
     before the slash. */
  EB.quelleFuer = function (marke) {
    var q = EB.DE.quelle || {};
    if (!marke) return '';
    var norm = function (s) { return String(s).toUpperCase().replace(/\s+/g, ''); };
    var ziel = norm(marke), erst = norm(String(marke).split('/')[0]);
    for (var k in q) {
      if (!q[k]) continue;
      var nk = norm(k);
      if (nk === ziel || nk === erst || norm(k.split('/')[0]) === erst) return q[k];
    }
    return '';
  };

  EB.de = function (v) { return EB.DE.urteil[v] || EB.DE.urteil[1]; };

  /* For a buyer the ruling splits in two questions that must not be merged:
     how much work does it take, and is there a catch for certain builds.
     Rows carrying a build exclusion also carry ordinary conditions, so folding
     them into one scale would either hide the exclusion or overstate the work. */
  EB.aufwand = function (r) {           // 0 nothing · 1 entry · 2 bodywork · -1 unread
    var k = EB.row.kinds(r);
    if (k.indexOf('bodywork') >= 0) return 2;
    if (k.length === 1 && k[0] === 'unknown') return -1;
    if (k.filter(function (x) { return x !== 'info' && x !== 'unknown'; }).length) return 1;
    return r.c !== undefined && EB.row.codes(r).length ? -1 : 0;
  };
  EB.hatAusschluss = function (r) { return EB.row.kinds(r).indexOf('exclusion') >= 0; };

  EB.DE.aufwandText = [
    { kurz: 'Passt ohne Eintragung',
      lang: 'Das Gutachten knüpft an diese Kombination keine Auflagen.' },
    { kurz: 'Passt mit Eintragung',
      lang: 'Abnahme nach § 19 (3) StVZO und Eintragung in die Fahrzeugpapiere.' },
    { kurz: 'Nacharbeit an der Karosserie nötig',
      lang: 'Radhaus oder Kotflügel müssen bearbeitet werden, dazu Abnahme und Eintragung.' }
  ];
  EB.DE.unklar = { kurz: 'Auflagen noch nicht erfasst',
    lang: 'Das Gutachten knüpft Auflagen an diese Zeile, deren Wortlaut hier noch nicht ' +
          'vorliegt.' };
  EB.DE.nichtFrei = { kurz: 'Für dieses Fahrzeug nicht freigegeben',
    lang: 'Diese Felge steht im Gutachten des Herstellers nicht für dieses Fahrzeug.' };
  EB.DE.nichtErfasst = { kurz: 'Für dieses Fahrzeug noch nicht erfasst',
    lang: 'Von dieser Marke sind noch nicht alle Gutachten ausgewertet. Das Fahrzeug kann ' +
          'freigegeben sein, ohne hier zu erscheinen — bitte das Gutachten des Herstellers ' +
          'prüfen.' };

  /* Ein Treffer, den wir nicht haben, hat zwei ganz verschiedene Ursachen: Die Felge
     ist für das Fahrzeug nicht freigegeben, oder das betreffende Gutachten ist noch
     nicht ausgewertet. Im W366-Format deckt jede Anlage genau einen Fahrzeughersteller
     ab, eine unvollständig ausgewertete Marke hat also systematisch Fahrzeuglücken.
     Beides gleich zu beantworten wäre ein falsches Nein — und kostet den Händler den
     Verkauf. */
  EB.markeVollstaendig = function (brand) {
    var cov = (D.summary && D.summary.coverage) || [];
    var teile = cov.filter(function (c) { return c.brand === brand; });
    if (!teile.length) return false;
    return teile.every(function (c) { return c.complete; });
  };
  EB.DE.ausschluss = 'Nicht an allen Ausführungen zulässig — das Gutachten schließt ' +
    'einzelne Ausstattungen aus. Bitte COC-Papier prüfen.';

  /* ---------------------------------------------------------- verdicts */
  EB.VERDICT = [
    { id: 0, key: 'free',      short: 'No entry needed',
      title: 'Fits without a registration entry',
      blurb: 'No conditions attached in the approval document.' },
    { id: 1, key: 'entry',     short: 'Registration',
      title: 'Fits — inspection and entry required',
      blurb: 'Conditions apply, but none of them touch the bodywork.' },
    { id: 2, key: 'bodywork',  short: 'Bodywork',
      title: 'Fits only after bodywork',
      blurb: 'The wheel arch or fender has to be modified before the wheel clears.' },
    { id: 3, key: 'depends',   short: 'Depends on your build',
      title: 'Allowed — unless your car is one of the excluded builds',
      blurb: 'The document rules out specific factory options. Check the COC paper.' },
    { id: 4, key: 'unread',    short: 'Conditions not read yet',
      title: 'Approved, but the conditions have not been read yet',
      blurb: 'The document attaches conditions to this combination and this build has ' +
             'not extracted their wording. Do not treat it as condition-free.' }
  ];
  EB.verdict = function (v) { return EB.VERDICT[v] || EB.VERDICT[1]; };

  EB.KIND_NOTE = {
    exclusion: 'Rules the wheel out on certain factory builds — brake size, wheel-size class, engine.',
    bodywork:  'Physical change to the car body: rolling or pulling the fender, trimming the liner.',
    brakes:    'Clearance against a specific brake caliper or disc diameter.',
    tpms:      'The tyre-pressure monitoring system has to be re-sensored or recalibrated.',
    hardware:  'Specific centring rings, bolts, nuts, caps, valves or balance weights must be used.',
    tyres:     'Restricts tyre type, speed rating, load index or snow chains.',
    stock:     'The rest of the car — brakes, steering, suspension — must be in factory condition.',
    paperwork: 'An inspection under §19(3) StVZO and an entry in the vehicle papers.',
    info:      'A note in the document that carries no separate task.',
    unknown:   'The code is on the vehicle line but its definition page has not been ' +
               'read yet. Look it up in the original document before quoting a price.'
  };

  /* Codes are keyed NAMESPACE|CODE so that A01 in one document family is not confused
     with A01 in another. Readers only ever see the bare code. */
  EB.bare = function (key) {
    var c = D.codes[key];
    return (c && c.code) || String(key).split('|').pop();
  };
  EB.def = function (key) { return D.codes[key] || { k: 'unknown', t: '', code: EB.bare(key) }; };

  /* ---------------------------------------------------------- cost model
     Typical German market ranges, 2026. These are a rate card, not a quote —
     every page shows the figures and lets the reader change them. */
  EB.RATES = {
    inspection:   { lo: 45,  hi: 90,  label: '§19(3) inspection at TÜV / DEKRA / GTÜ' },
    entry:        { lo: 15,  hi: 35,  label: 'Entry in the vehicle papers (Zulassungsstelle)' },
    fitting:      { lo: 40,  hi: 80,  label: 'Mount and balance four wheels' },
    rings:        { lo: 10,  hi: 25,  label: 'Centring rings, set of four' },
    bolts:        { lo: 25,  hi: 70,  label: 'Bolts or nuts to the required length' },
    tpms_cal:     { lo: 0,   hi: 40,  label: 'Re-teach the pressure monitoring system' },
    tpms_sensor:  { lo: 120, hi: 320, label: 'New TPMS sensors, set of four' },
    roll:         { lo: 150, hi: 400, label: 'Roll the fender lips (Bördeln)' },
    pull:         { lo: 350, hi: 900, label: 'Pull and reshape the fenders (Ziehen)' },
    liner:        { lo: 50,  hi: 160, label: 'Trim or reseat the wheel-arch liners' }
  };

  /* Which rate lines a row triggers. Bodywork splits by how the code reads:
     "Anlegen / Freigängigkeit" is a liner job, "Ausstellen" is a fender job. */
  EB.costLines = function (r, rates) {
    rates = rates || EB.RATES;
    var ks = EB.row.kinds(r), cs = EB.row.codes(r), out = [];
    function add(key) {
      if (out.some(function (x) { return x.key === key; })) return;
      var t = rates[key]; if (t) out.push({ key: key, lo: t.lo, hi: t.hi, label: t.label });
    }
    add('fitting');
    if (ks.length === 1 && ks[0] === 'unknown') { add('inspection'); add('entry'); return out; }
    if (ks.indexOf('paperwork') >= 0 || ks.indexOf('bodywork') >= 0 ||
        ks.indexOf('exclusion') >= 0 || ks.indexOf('tyres') >= 0) {
      add('inspection'); add('entry');
    }
    if (ks.indexOf('hardware') >= 0) { add('rings'); add('bolts'); }
    if (ks.indexOf('tpms') >= 0) {
      var sensor = cs.some(function (c) {
        return /sensor|art\.?\s*nr/i.test(EB.def(c).t || '');
      });
      add(sensor ? 'tpms_sensor' : 'tpms_cal');
    }
    if (ks.indexOf('bodywork') >= 0) {
      var txt = cs.map(function (c) { return EB.def(c).t || ''; }).join(' ').toLowerCase();
      if (/ausstellen|heckschürze|frontschürze|verbreiter|karosserieteil/.test(txt)) add('pull');
      else if (/bördel|boerdel|umlegen|abschneid/.test(txt)) add('roll');
      if (/anlegen|innenkotflügel|radhausausschnitt|freigäng/.test(txt)) add('liner');
      if (!out.some(function (x) { return ['pull', 'roll', 'liner'].indexOf(x.key) >= 0; })) add('roll');
    }
    return out;
  };
  EB.costTotal = function (lines) {
    return lines.reduce(function (a, l) { return { lo: a.lo + l.lo, hi: a.hi + l.hi }; },
                        { lo: 0, hi: 0 });
  };

  /* ---------------------------------------------------------- indexes */
  function buildIndex() {
    var byMake = new Map(), models = new Map();
    D.rows.forEach(function (r, i) {
      list(r.mk).forEach(function (m) {
        if (!byMake.has(m)) byMake.set(m, []);
        byMake.get(m).push(i);
        var key = m + '||' + str(r.mo);
        if (!models.has(key)) models.set(key, { make: m, model: str(r.mo), rows: [] });
        models.get(key).rows.push(i);
      });
    });
    D.index = {
      byMake: byMake,
      makes: Array.from(byMake.keys()).sort(function (a, b) {
        return byMake.get(b).length - byMake.get(a).length;
      }),
      models: models
    };
  }

  EB.modelsFor = function (make) {
    var out = [];
    D.index.models.forEach(function (v) { if (v.make === make) out.push(v); });
    out.sort(function (a, b) { return a.model.localeCompare(b.model, 'de'); });
    return out;
  };

  /* ---------------------------------------------------------------- Feld K
     Die EG-Typgenehmigungsnummer aus der Zulassungsbescheinigung Teil I:

         e1 * 2007/46 * 0490 * 02
         ^^   ^^^^^^^   ^^^^   ^^ Nachtrag
         |    |         laufende Nummer
         |    Richtlinie
         Land (e1 = Deutschland)

     Gesucht wird nach den ersten drei Teilen. Den Nachtrag kürzen die Gutachten
     fast immer ab, er taugt deshalb nicht als Schlüssel.

     Die Eingabe wird großzügig gelesen: Sternchen, Leerzeichen oder Bindestriche
     als Trenner, Groß- und Kleinschreibung gleich, führende Nullen egal, "DE"
     statt "e1". Wer die Nummer vom Schein abtippt, soll nicht an der Schreibweise
     scheitern. */
  EB.genehmigungBasis = function (raw) {
    var s = String(raw || '').trim();
    if (!s) return null;
    var m = s.match(
      /^(?:(e\d{1,2})|DE|D)\s*[*\-\s]\s*(\d{2,4}\s*\/\s*\d{2,3})\s*[*\-\s]\s*(\d+)/i);
    if (!m) return null;
    var land = (m[1] || 'e1').toLowerCase();
    var num = m[3].replace(/^0+/, '') || '0';
    return land + '*' + m[2].replace(/\s+/g, '') + '*' + num;
  };

  /* Die Fahrzeuge zu einer Genehmigungsnummer, als [{make, model}].
     Leeres Ergebnis heißt: diese Nummer steht in keinem der ausgewerteten
     Gutachten — nicht, dass das Rad unzulässig wäre. */
  EB.fahrzeugeZuGenehmigung = function (raw) {
    var base = EB.genehmigungBasis(raw);
    if (!base || !D.appr) return { base: base, treffer: [] };
    var list = D.appr[base] || [];
    return {
      base: base,
      treffer: list.map(function (p) { return { make: p[0], model: p[1] }; })
    };
  };

  /* Search across make, model, chassis code and type-approval number. */
  EB.search = function (q, limit) {
    q = (q || '').trim().toLowerCase();
    if (q.length < 2) return [];
    var hits = [], seen = new Set();
    D.index.models.forEach(function (v, key) {
      var hay = (v.make + ' ' + v.model).toLowerCase();
      if (hay.indexOf(q) >= 0 && !seen.has(key)) { seen.add(key); hits.push(v); }
    });
    if (hits.length < (limit || 40)) {
      D.rows.forEach(function (r, i) {
        var ch = list(r.ch).join(' ').toLowerCase();
        var ta = list(r.ta).join(' ').toLowerCase();
        if (ch.indexOf(q) >= 0 || ta.indexOf(q) >= 0) {
          var m = list(r.mk)[0] || '—', key = m + '||' + str(r.mo);
          if (!seen.has(key) && D.index.models.has(key)) {
            seen.add(key); hits.push(D.index.models.get(key));
          }
        }
      });
    }
    return hits.slice(0, limit || 40);
  };

  /* ---------------------------------------------------------- stats */
  EB.statsFor = function (rowIdx) {
    var v = [0, 0, 0, 0, 0], kinds = {}, docsSeen = new Set();
    rowIdx.forEach(function (i) {
      var r = D.rows[i];
      v[r.v]++; docsSeen.add(r.d);
      list(r.k).forEach(function (k) { kinds[k] = (kinds[k] || 0) + 1; });
    });
    return { n: rowIdx.length, v: v, kinds: kinds, docs: docsSeen.size };
  };

  EB.pct = function (a, b) { return b ? Math.round(1000 * a / b) / 10 : 0; };
  EB.eur = function (n) { return '€' + Math.round(n).toLocaleString('de-DE'); };

  /* ---------------------------------------------------------- boot */
  EB.load = function (onReady, onError) {
    fetch('dataset.json')
      .then(function (res) {
        if (!res.ok) throw new Error('HTTP ' + res.status);
        return res.json();
      })
      .then(function (json) {
        D = json; P = json.pool; EB.data = D;
        buildIndex();
        onReady(D);
      })
      .catch(function (e) { (onError || function () {})(e); });
  };

  global.EB = EB;
})(window);
