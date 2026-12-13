-- ---------------------------------------------------------------------------
-- Eintragbar — Wortschatz
--
-- Marken, Schreibweisen und Modellnamen sind Daten, nicht Code. Wer eine
-- Marke falsch zugeordnet findet, ergänzt hier eine Zeile und ruft auf:
--
--     python3 load_vocab.py && python3 resolve.py
--
-- make_alias    Schreibweisen in der Hersteller- oder Kopfangabe
-- model_pattern Modellnamen in der Verkaufsbezeichnung. priority staffelt die
--               Prüfung: Mercedes (10) vor VW (30), damit "Marco Polo" nicht
--               als Polo gelesen wird; MG (10) vor Audi (30), damit
--               "MG S5 EV" kein S5 wird.
-- non_make      Begriffe in der Herstellerspalte, die keine Fahrzeugmarke
--               sind: der Felgenhersteller, Konzernnamen, Logonamen.
--
-- Die Muster sind reguläre Ausdrücke und werden ohne Rücksicht auf Groß- und
-- Kleinschreibung geprüft. \b ist eine Wortgrenze: \bmg\b trifft "MG ZS",
-- nicht "AMG".
-- ---------------------------------------------------------------------------

DELETE FROM make_alias;
DELETE FROM model_pattern;
DELETE FROM non_make;


-- Marken -------------------------------------------------------------------
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Aiways', 'aiways');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Alfa Romeo', 'alfaromeo');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Audi', 'audi');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('BMW', 'bmw');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('BYD', 'byd');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Cadillac', 'cadillac');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Chery', 'chery');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Chevrolet / GM', 'chevroletgm');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Citroen / DS', 'citroends');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Daihatsu', 'daihatsu');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Fiat / Lancia', 'fiatlancia');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Ford', 'ford');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('GWM / Ora', 'gwmora');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Geely / Lynk&Co', 'geelylynkco');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Honda', 'honda');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Hyundai', 'hyundai');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Isuzu', 'isuzu');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Iveco', 'iveco');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Jaguar Land Rover', 'jaguarlandrover');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Jeep / Chrysler', 'jeepchrysler');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Kia', 'kia');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('LEVC', 'levc');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('MAN', 'man');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('MG', 'mg');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('MINI', 'mini');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Maserati', 'maserati');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Maxus', 'maxus');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Mazda', 'mazda');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Mercedes-Benz', 'mercedesbenz');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Mitsubishi', 'mitsubishi');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('NIO', 'nio');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Nissan', 'nissan');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Opel', 'opel');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Peugeot', 'peugeot');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Polestar', 'polestar');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Porsche', 'porsche');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Renault / Dacia', 'renaultdacia');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('SAAB', 'saab');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Seat / Cupra', 'seatcupra');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Skoda', 'skoda');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('SsangYong', 'ssangyong');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Subaru', 'subaru');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Suzuki', 'suzuki');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Tesla', 'tesla');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Toyota / Lexus', 'toyotalexus');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('VW', 'vw');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('VinFast', 'vinfast');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('Volvo', 'volvo');
INSERT OR IGNORE INTO make(name, sort_name) VALUES ('smart', 'smart');

-- Schreibweisen der Hersteller ---------------------------------------------
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'volkswagen|^vw\b|\bvw\b|\bvolksw', 0 FROM make WHERE name = 'VW';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'mercedes|daimler|\bbenz\b|^db$|\bdb\b|evobus', 1 FROM make WHERE name = 'Mercedes-Benz';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bbmw\b|bayerische\s*motoren', 2 FROM make WHERE name = 'BMW';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\baudi\b|\bquattro\b', 3 FROM make WHERE name = 'Audi';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'skoda|škoda', 4 FROM make WHERE name = 'Skoda';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bseat\b|cupra', 5 FROM make WHERE name = 'Seat / Cupra';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bopel\b|vauxhall|adam\s*opel', 6 FROM make WHERE name = 'Opel';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bford\b', 7 FROM make WHERE name = 'Ford';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'renault|dacia', 8 FROM make WHERE name = 'Renault / Dacia';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'peugeot', 9 FROM make WHERE name = 'Peugeot';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'citro|^ds$|\bds\s*auto', 10 FROM make WHERE name = 'Citroen / DS';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bfiat\b|abarth|lancia|^fca\b|\bfca\b', 11 FROM make WHERE name = 'Fiat / Lancia';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'alfa', 12 FROM make WHERE name = 'Alfa Romeo';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bjeep\b|chrysler|\bdodge\b|\bram\b', 13 FROM make WHERE name = 'Jeep / Chrysler';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'hyundai', 14 FROM make WHERE name = 'Hyundai';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bkia\b', 15 FROM make WHERE name = 'Kia';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'toyota|lexus|\btmmf\b|\btmuk\b', 16 FROM make WHERE name = 'Toyota / Lexus';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'nissan|infiniti', 17 FROM make WHERE name = 'Nissan';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'mazda', 18 FROM make WHERE name = 'Mazda';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'honda', 19 FROM make WHERE name = 'Honda';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'mitsubishi', 20 FROM make WHERE name = 'Mitsubishi';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '^diamond$', 21 FROM make WHERE name = 'Mitsubishi';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'subaru|fuji\s*heavy', 22 FROM make WHERE name = 'Subaru';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'suzuki', 23 FROM make WHERE name = 'Suzuki';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'volvo', 24 FROM make WHERE name = 'Volvo';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'land\s*rover|jaguar|range\s*rover|\bjlr\b', 25 FROM make WHERE name = 'Jaguar Land Rover';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'porsche', 26 FROM make WHERE name = 'Porsche';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bmini\b', 27 FROM make WHERE name = 'MINI';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bsmart\b', 28 FROM make WHERE name = 'smart';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'tesla', 29 FROM make WHERE name = 'Tesla';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bmg\b|\bsaic\b|morris\s*gar', 30 FROM make WHERE name = 'MG';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'chevrolet|daewoo|general\s*motors|\bgm\b', 31 FROM make WHERE name = 'Chevrolet / GM';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bbyd\b', 32 FROM make WHERE name = 'BYD';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'iveco', 33 FROM make WHERE name = 'Iveco';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bman\b(?!u)', 34 FROM make WHERE name = 'MAN';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bnio\b', 35 FROM make WHERE name = 'NIO';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'polestar', 36 FROM make WHERE name = 'Polestar';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bcadillac\b', 37 FROM make WHERE name = 'Cadillac';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, 'maserati', 38 FROM make WHERE name = 'Maserati';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bssangyong\b|\bkgm\b', 39 FROM make WHERE name = 'SsangYong';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bisuzu\b', 40 FROM make WHERE name = 'Isuzu';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bchery\b|omoda|jaecoo', 41 FROM make WHERE name = 'Chery';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\blynk\b|geely', 42 FROM make WHERE name = 'Geely / Lynk&Co';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bora\b|great\s*wall|\bgwm\b|\bwey\b', 43 FROM make WHERE name = 'GWM / Ora';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bvinfast\b', 44 FROM make WHERE name = 'VinFast';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bmaxus\b|\bldv\b', 45 FROM make WHERE name = 'Maxus';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bsaab\b', 46 FROM make WHERE name = 'SAAB';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\bdaihatsu\b', 47 FROM make WHERE name = 'Daihatsu';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\blevc\b|london\s*electric', 48 FROM make WHERE name = 'LEVC';
INSERT INTO make_alias(make_id, pattern, priority) SELECT id, '\baiways\b|\bjiangling\b', 49 FROM make WHERE name = 'Aiways';

-- Modellnamen -------------------------------------------------------------

--   priority 10
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bmg\b|\bmg\s?\d\b|\bmg[bcf]\b|\bmarvel\b|\bcyberster\b|\bzs\s?ev\b', 10, NULL FROM make WHERE name = 'MG';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bquattroporte\b|\bghibli\b|\blevante\b|\bgrecale\b|\bgranturismo\b', 10, NULL FROM make WHERE name = 'Maserati';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bamg\b|klasse|\beq[a-z]\b|\bsl[kc]\b|\bgl[abcekse]\b|\bcl[aes]\b|\bml\s*\d|\bmarco\s*polo\b|\bvito\b|\bsprinter\b|\bcitan\b|\bviano\b|\bmaybach\b', 10, NULL FROM make WHERE name = 'Mercedes-Benz';

--   priority 20
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\b\d\s*er\s*reihe\b|\bx[1-7]\b|\bi[34578]\b|\bz4\b|\bix[13]\b', 20, NULL FROM make WHERE name = 'BMW';
--   Anhänge schreiben die X-Reihe ohne Ziffer
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bx-?reihe\b', 20, 'Anhänge schreiben die X-Reihe ohne Ziffer' FROM make WHERE name = 'BMW';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bxc\d{2}\b|\b[sv][4-9]0\b|\bc30\b|\bc40\b|\bex\d{2}\b|\bec\d{2}\b', 20, NULL FROM make WHERE name = 'Volvo';

--   priority 30
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\b(?:rs\s?)?[as]\s?[3-8]\b|\b(?:rs\s?)?s?q[2-8]\b|\btts?\b|\brs\s?[3-8]\b|\be-tron\b|\ballroad\b', 30, NULL FROM make WHERE name = 'Audi';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bfocus\b|\bgalaxy\b|\bs-max\b|\bc-max\b|\bmondeo\b|\bedge\b|\bpuma\b|\btransit\b|\btourneo\b|\bexplorer\b|\bcapri\b|\bkuga\b|\bfiesta\b|\bmustang\b|\branger\b|\becosport\b|\bb-max\b|\bescort\b|\bprobe\b|\bmaverick\b|\bescape\b', 30, NULL FROM make WHERE name = 'Ford';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\baltea\b|\btoledo\b|\bleon\b|\bfreetrack\b|\bx-perience\b|\bateca\b|\bexeo\b|\btarraco\b|\bformentor\b|\bborn\b|\bibiza\b|\barona\b|\balhambra\b|\bterramar\b|\btavascan\b|\bcordoba\b|\braval\b', 30, NULL FROM make WHERE name = 'Seat / Cupra';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\boctavia\b|\bfabia\b|\bsuperb\b|\byeti\b|\bkodiaq\b|\bkaroq\b|\benyaq\b|\belroq\b|\bscala\b|\bkamiq\b|\brapid\b|\bcitigo\b|\broomster\b|\bfelicia\b|\bpraktik\b', 30, NULL FROM make WHERE name = 'Skoda';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bgolf\b|\bpassat\b|\bjetta\b|\bbeetle\b|\btiguan\b|\btouran\b|\bt-roc\b|\bt-cross\b|\bcaddy\b|\barteon\b|\bscirocco\b|\beos\b|\bid\.?\s?\d\b|\btouareg\b|\bsharan\b|\bamarok\b|\bpolo\b|\bbora\b|\blupo\b|\bphaeton\b|\bcrafter\b|\bmultivan\b|\btransporter\b', 30, NULL FROM make WHERE name = 'VW';

--   priority 40
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bu5\b', 40, NULL FROM make WHERE name = 'Aiways';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\btonale\b|\bgiulia\b|\bgiulietta\b|\bstelvio\b|\bmito\b|\bbrera\b|\bjunior\b', 40, NULL FROM make WHERE name = 'Alfa Romeo';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bdolphin\b|\batto\b|\bseal\b|\bsealion\b|\btang\b|\bsong\b', 40, NULL FROM make WHERE name = 'BYD';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\baveo\b|\bcruze\b|\bcaptiva\b|\bspark\b|\borlando\b|\btrax\b|\bmatiz\b|\blacetti\b|\bkalos\b|\bnubira\b|\bepica\b|\bleganza\b|\bmalibu\b', 40, NULL FROM make WHERE name = 'Chevrolet / GM';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bc-crosser\b|\bberlingo\b|\bjumpy\b|\bjumper\b|\bc-zero\b|\bc-elysee\b|\bspacetourer\b|\bxsara\b|\bsaxo\b|\bnemo\b|\bc[1-8]\s*(?:picasso|aircross)\b|\bds\s?\d\b', 40, NULL FROM make WHERE name = 'Citroen / DS';
--   C5 X; der Anhang nennt nur den Konzern PSA
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bc5\s*x\b', 40, 'C5 X; der Anhang nennt nur den Konzern PSA' FROM make WHERE name = 'Citroen / DS';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bterios\b|\bcuore\b|\bsirion\b|\bmateria\b|\bcopen\b', 40, NULL FROM make WHERE name = 'Daihatsu';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bpunto\b|\bpanda\b|\btipo\b|\bdoblo\b|\bducato\b|\bbravo\b|\bstilo\b|\bcroma\b|\bsedici\b|\bqubo\b|\bfiorino\b|\bfreemont\b|\bmultipla\b|\bypsilon\b|\bmusa\b|\bphedra\b', 40, NULL FROM make WHERE name = 'Fiat / Lancia';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bcivic\b|\bjazz\b|\bcr-v\b|\bhr-v\b|\baccord\b|\binsight\b|\bstream\b|\bfr-v\b|\blegend\b', 40, NULL FROM make WHERE name = 'Honda';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bi\s?[12345]0\b|\bix\d{2}\b|\bkona\b|\bkauai\b|\btucson\b|\bsanta\s*fe\b|\belantra\b|\bveloster\b|\bnexo\b|\bioniq\d?\b|\bxg\d{3}\b|\bgetz\b|\baccent\b|\bterracan\b|\bsonata\b|\bbayon\b|\btrajet\b|\bgalloper\b|\bgrandeur\b', 40, NULL FROM make WHERE name = 'Hyundai';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bdiscovery\b|\bfreelander\b|\bdefender\b|\bevoque\b|\bvelar\b|\brange\s*rover\b|\b[efi]-pace\b|\bxf\b|\bxe\b|\bxj\b', 40, NULL FROM make WHERE name = 'Jaguar Land Rover';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bcaliber\b|\bcompass\b|\bpatriot\b|\bsebring\b|\bavenger\b|\bflavia\b|\bwrangler\b|\bcherokee\b|\brenegade\b|\bvoyager\b|\b300c\b|\bpt\s*cruiser\b|\bnitro\b|\bjourney\b|\bgladiator\b', 40, NULL FROM make WHERE name = 'Jeep / Chrysler';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bvenga\b|\bsoul\b|\bcarens\b|\brondo\b|\bniro\b|\boptima\b|\bsorento\b|\bsportage\b|\bcee''?d\b|\bceed\b|\bpicanto\b|\brio\b|\bstonic\b|\bxceed\b|\bproceed\b|\bstinger\b|\bev[2-9]\b|\bcarnival\b|\bmagentis\b|\bmohave\b|\bopirus\b|\bk4\b', 40, NULL FROM make WHERE name = 'Kia';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\btx\b', 40, NULL FROM make WHERE name = 'LEVC';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bcountryman\b|\bclubman\b|\bcooper\b|\bpaceman\b|\baceman\b', 40, NULL FROM make WHERE name = 'MINI';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bcx-\d\b|\bmx-\d\b|\brx-8\b', 40, NULL FROM make WHERE name = 'Mazda';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\blancer\b|\bpajero\b|\boutlander\b|\basx\b|\bcolt\b|\bspace\s*star\b|\beclipse\b|\bl200\b|\bgrandis\b|\bcarisma\b', 40, NULL FROM make WHERE name = 'Mitsubishi';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bqashqai\b|\bjuke\b|\bmicra\b|\bx-trail\b|\bnavara\b|\bprimera\b|\balmera\b|\bpathfinder\b|\bmurano\b|\bleaf\b|\bariya\b|\bpulsar\b|\bnv[23]00\b|\bkubistar\b|\binterstar\b|\btownstar\b|\bmaxima\b|\b200sx\b|\bqx\d{2}\b|\bq[356]0\b', 40, NULL FROM make WHERE name = 'Nissan';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bastra\b|\bcorsa\b|\binsignia\b|\bmeriva\b|\bzafira\b|\bmokka\b|\badam\b|\bkarl\b|\bagila\b|\bantara\b|\bvectra\b|\bsignum\b|\bcombo\b|\bvivaro\b|\bmovano\b|\bcrossland\b|\bgrandland\b|\bampera\b|\btigra\b|\bomega\b|\bfrontera\b|\bcampo\b', 40, NULL FROM make WHERE name = 'Opel';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bpartner\b|\bexpert\b|\bboxer\b|\brifter\b|\btraveller\b|\b(?:10[678]|20[5678]|30[6789]|40[5678]|508|60[57]|1007|2008|3008|4007|4008|5008)\b', 40, NULL FROM make WHERE name = 'Peugeot';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bpolestar\s*\d\b', 40, NULL FROM make WHERE name = 'Polestar';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bmacan\b|\bcayenne\b|\bpanamera\b|\btaycan\b|\bboxster\b|\bcayman\b', 40, NULL FROM make WHERE name = 'Porsche';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bclio\b|\bmegane\b|\bscenic\b|\bkangoo\b|\blaguna\b|\btwingo\b|\bcaptur\b|\bkadjar\b|\bzoe\b|\btalisman\b|\bespace\b|\btrafic\b|\bmaster\b|\bduster\b|\bsandero\b|\blogan\b|\bjogger\b|\bspring\b|\barkana\b|\baustral\b|\bmodus\b|\bfluence\b|\bkoleos\b|\blodgy\b|\bdokker\b|\bbigster\b', 40, NULL FROM make WHERE name = 'Renault / Dacia';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bkorando\b|\brexton\b|\btivoli\b|\bactyon\b|\bmusso\b|\brodius\b|\btorres\b', 40, NULL FROM make WHERE name = 'SsangYong';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bimpreza\b|\bforester\b|\blegacy\b|\boutback\b|\blevorg\b|\btribeca\b|\bjusty\b|\bbrz\b|\bsolterra\b', 40, NULL FROM make WHERE name = 'Subaru';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bswift\b|\bvitara\b|\bkizashi\b|\bsx4\b|\bignis\b|\bjimny\b|\bbaleno\b|\bsplash\b|\bcelerio\b|\bacross\b|\bswace\b', 40, NULL FROM make WHERE name = 'Suzuki';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bmodel\s*[3sxy]\b', 40, NULL FROM make WHERE name = 'Tesla';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bauris\b|\bproace\b|\byaris\b|\bcorolla\b|\bavensis\b|\brav\s?4\b|\bprius\b|\baygo\b|\bhilux\b|\bverso\b|\bcamry\b|\bc-hr\b|\bland\s*cruiser\b|\bsupra\b|\bbz4x\b|\bcarina\b|\bcelica\b|\bprevia\b|\bmr2\b|\burban\s*cruiser\b|\bhighlander\b|\bgr\s?86\b|\bgt86\b', 40, NULL FROM make WHERE name = 'Toyota / Lexus';
INSERT INTO model_pattern(make_id, pattern, priority, note) SELECT id, '\bfortwo\b|\bforfour\b', 40, NULL FROM make WHERE name = 'smart';

-- keine Fahrzeugmarken ----------------------------------------------------
INSERT INTO non_make(pattern, note) VALUES ('^(ad\s*vimotion|vimotion)$', 'Felgenhersteller, kein Fahrzeughersteller');
INSERT INTO non_make(pattern, note) VALUES ('^(stellantis|psa|groupe\s*psa|fca)$', 'Konzernname, keine Fahrzeugmarke');
INSERT INTO non_make(pattern, note) VALUES ('^alcar$', 'Felgenhersteller');
