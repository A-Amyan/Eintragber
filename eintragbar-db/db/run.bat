@echo off
REM Der ganze Durchlauf: Rohdaten -> Datenbank -> Pruefung -> dataset.json.
REM Bricht bei jedem Fehler ab, damit nie eine halbe Auswertung auf die Seite geht.
setlocal
cd /d "%~dp0"

echo == 1/11 Rohdaten einlesen
python load.py                          || goto :fehler
echo.
echo == 2/11 Korrekturen einspielen
python override.py --load overrides.tsv || goto :fehler
echo.
echo == 3/11 Anzugsmomente stur nachlesen
REM Die Rohauswertung gab von 1.222 Paaren (Moment, Fahrzeugtyp) nur 344
REM zurueck. Das Moment steht im Gutachten JE FAHRZEUGTYP; wo die Zuordnung
REM fehlt, sagt das Blatt "im Gutachten nachschlagen", obwohl der Wert dasteht.
REM momente_gelesen.tsv entsteht einmal mit
REM   python momente.py lesen <pdf-verzeichnis>
REM LAEUFT VOR repair_moment.py: die von Hand am Seitenbild geprueften
REM Dokumente sind die letzte Instanz und duerfen nicht ueberschrieben werden.
python momente.py setzen                || goto :fehler
echo.
echo == 4/11 Anzugsmomente richtigstellen (von Hand geprueft)
REM load.py schreibt die Momente aus der Rohauswertung - und die sind fuer 14
REM Gutachten falsch: die Zahl stammt dort aus der Spalte rechts vom Moment,
REM dem Fahrzeugtyp. Ohne diesen Schritt stehen wieder 1 bis 23 Nm in der
REM Datenbank, der Waechter im Export verschweigt sie, und das Blatt sagt
REM wieder "im Gutachten nachschlagen".
python repair_moment.py setzen          || goto :fehler
echo.
echo == 5/11 Beiblaetter ohne Auswertung einspielen
REM Zwoelf Dokumente haben keine Auswertung - auf ihnen steht kein Fliesstext:
REM Skizzen der Nacharbeitsprofile, Verzeichnisse der technischen Unterlagen,
REM der Vordruck der Anbauabnahme. Ihre Koepfe stehen von Hand in anhaenge.tsv.
REM Ohne diesen Schritt nennt das Werkstattblatt die Zeichnung, auf die jede
REM Nacharbeitsauflage verweist, wieder nur allgemein.
python annex.py setzen                  || goto :fehler
echo.
echo == 6/11 Raddaten stur nachlesen
REM KBA-P stand in 230 von 414 Dokumenten als `00126-` statt `00126-00`.
REM Dazu Lochkreis, Einpresstiefe und Mittenloch je Radausfuehrung.
REM raddaten.tsv entsteht einmal mit
REM   python raddaten.py lesen <pdf-verzeichnis>
python raddaten.py setzen               || goto :fehler
echo.
echo == 7/11 Nacharbeitsprofile stur nachlesen
REM Die Rohauswertung hat von 10.492 Masszeilen der Quelle nur 9.472
REM zurueckgegeben und bei 1.146 davon nur das erste Mass - und das bei der
REM regelmaessigsten Tabelle des Bestands. nacharbeit.tsv traegt sie Zeile fuer
REM Zeile aus der Textschicht, mit Marker (xy / yy / xx), damit das Blatt weiss,
REM ob a + b eine Breite ist oder a bis b eine Spanne. Die TSV entsteht einmal
REM mit `python nacharbeit.py lesen <pdf-verzeichnis>` und bleibt dann liegen.
python nacharbeit.py setzen             || goto :fehler
echo.
echo == 8/11 Hersteller aus der Blockueberschrift nachtragen
REM In vielen Gutachten steht der Fahrzeughersteller nicht in der Zeile, sondern
REM als Ueberschrift ueber einem Block von Zeilen. Die Auswertung hat ihn nicht
REM durchgereicht: 4.494 Zeilen hatten gar keine Herstellerangabe. Dieser
REM Schritt traegt sie als raw_make nach - entschieden wird danach in resolve.py.
python hersteller.py setzen             || goto :fehler
echo.
echo == 9/11 Hersteller zuordnen
python resolve.py                       || goto :fehler
echo.
echo == 10/11 Pruefen
python audit_leaks.py                   || goto :fehler
echo.
echo == 11/11 dataset.json schreiben
python export.py                        || goto :fehler
goto :eof

:fehler
echo.
echo ABGEBROCHEN - siehe Meldung oben.
exit /b 1
