# Feature `siem`: SIEM-Use-Cases

Ein Use Case sagt IT-Security, welche Log-Ereignisse auf einen Angriff hindeuten und was bei einem Alarm geschieht. Zwei
Leser in zwei Lagen: Wer die Regel baut, muss es allein mit der Seite können, ohne den Code zu lesen. Wer den Alarm
bekommt, braucht sofort die Reaktion.

Für Seiten unter `<path>/siem/` ersetzt der Aufbau hier die vier Diátaxis-Typen. Alles andere aus dem Skill gilt
weiter. Im Index der Doku stehen der SIEM-Index und jede Use-Case-Seite mit dem Typ Referenz.

## Was das Projekt vorgibt

Diese Angaben stehen in `features.siem.instructions`, im vorhandenen SIEM-Index oder im Auftrag:

- **Application Owner:** wer Alarme beantwortet.
- **Prioritäten:** welche es gibt und wie je Priorität benachrichtigt wird.
- **Testumgebungen:** wo Alarme ausgelöst werden dürfen.
- **Bedeutung von Feldern,** die der Code nicht verrät, etwa woher eine Benutzer-ID stammt.

Fehlen Owner, Prioritäten oder Testumgebung, frage danach, bevor du schreibst, und schlage vor, die Antwort in die
Config aufzunehmen. Erfinde keine Teams, Alarmwege oder Umgebungen: Im Ernstfall ruft sonst jemand ins Leere. Ist keine
Antwort zu bekommen, bleibt die Seite `Entwurf`, und die Stelle lautet „offen“.

## Ort und Namen

- Use Cases stehen nur in Dokus mit diesem Feature. Schwellen und Erkennungslogik verraten einem Angreifer, wie er
  darunter bleibt, und gehören deshalb nie vor Endbenutzer.
- Ein Use Case erkennt ein Angriffsmuster mit einer Regel. Verwandte Muster, etwa viele Versuche gegen ein Konto und
  wenige Versuche gegen viele Konten, sind eigene Use Cases. Schreib den, der beauftragt ist, und schlage die anderen im
  Abschluss vor. Nennt der Auftrag nur den Oberbegriff, sag, welches Muster du gewählt hast.
- Je Use Case eine Seite: `<path>/siem/SIEM-NNNN-<thema>.md`, vier Ziffern, `<thema>` wie andere Dateinamen.
- Nummern laufen fort und werden nie neu vergeben. Ein verworfener Use Case behält Seite und Nummer, bekommt den Status
  `verworfen` und nennt im Sachverhalt den Grund.
- `<path>/siem/index.md` ist der SIEM-Index. Passe ihn an, sobald sich ein Use Case, sein Status, seine Priorität oder
  seine ATT&CK-Zuordnung ändert.

Überschriften, Status und Prioritäten stehen in der Sprache der Doku, zum Beispiel englisch `Summary`, `Detection`,
`Data source`, `Sample log line`, `Tuning`, `Triggering a test alert`, `Response` und `draft`, `agreed`, `implemented`,
`rejected`. Gibt es schon Use Cases, übernimm deren Wortlaut. Feldnamen, Werte und ATT&CK-IDs bleiben wörtlich.

## Aufbau einer Use-Case-Seite

Titel `# SIEM-NNNN <Titel>`, dann diese Teile in dieser Reihenfolge: einordnen, Regel bauen, prüfen, reagieren. Ein Teil
ohne Inhalt bleibt mit `–` stehen, damit sich alle Seiten gleich lesen.

1. **Metadaten** als Tabelle ohne eigene Überschrift:
   - Status: `Entwurf`, `abgestimmt`, `umgesetzt` oder `verworfen`
   - Priorität
   - ATT&CK: Taktik, Technik-ID mit Name und Link, Version der Matrix
   - Application Owner
   - Stand: Datum der letzten Änderung
   Direkt unter der Tabelle steht ein Link zur Reaktion, zum Beispiel „Alarm bekommen? Weiter zur [Reaktion](#reaktion).“
   Wer nachts alarmiert wird, soll nicht erst an der Regel vorbeilesen.
2. **Sachverhalt:** das Risiko in zwei oder drei Sätzen und warum es hier zählt.
3. **Erkennung:** Tabelle mit Filter, Gruppierung („je“), was gezählt wird, Schwelle und Zeitfenster. Was nicht in die
   Spalten passt, etwa eine Korrelation, steht als Satz darunter.
4. **Datenquelle:** woher die Logs kommen, dann eine Tabelle der Felder, die die Regel liest: voller Feldname, fester
   Wert oder `–`, Bedeutung.
5. **Beispiel-Logzeile:** je Ereignis, das die Regel liest, eine vollständige Zeile, so wie das System sie schreibt.
6. **Tuning:** bekannte Fehlalarme und Ausnahmen, jeweils mit dem Feld, das sie ausschließt.
7. **Auslösen zum Test:** ausführbare Schritte samt der Zahl der Wiederholungen, die die Schwelle braucht. Nur in einer
   Testumgebung, nie in Produktion.
8. **Reaktion:** wer nach dem Alarm was tut, in der Reihenfolge des Handelns. Was für alle Use Cases gilt, steht im
   SIEM-Index und wird verlinkt.

## Regeln für den Inhalt

- **Nur Felder, die das System wirklich schreibt.** Schreib sie exakt wie in der Logzeile, mit vollem Pfad. Nutzt das
  Projekt ein Schema wie ECS, gelten dessen Namen; sonst die Namen aus dem Code. Fehlt ein Feld oder Ereignis, bleibt der
  Use Case `Entwurf`, und die Datenquelle nennt, was fehlt.
- **Sag, wem ein Wert zu trauen ist.** Was der Aufrufer selbst schickt, etwa User-Agent oder ungeprüfte Proxy-Header, kann
  er fälschen. Eine Regel, die sich darauf stützt, nennt das.
- **Beispielzeilen** stammen aus einer Testumgebung, einem Testlauf oder werden am Log-Code nachgebildet; melde im
  Abschluss, was davon zutrifft. Personen, Adressen und Token sind sichtbar erfunden, IP-Adressen aus den
  Dokumentationsbereichen wie `192.0.2.0/24`.
- **Schwellen** sind Startwerte, solange niemand gemessen hat. Begründe sie aus dem Verhalten des Systems, etwa einer
  Sperre nach fünf Versuchen, und sag im SIEM-Index, wann sie überprüft werden.
- **ATT&CK** ordnet ein, damit Security filtern und die Abdeckung prüfen kann. Schlag Technik und aktuelle Version auf
  [attack.mitre.org](https://attack.mitre.org/) nach. Geht das nicht, melde die Angabe als ungeprüft. Passt keine
  Technik, steht `–` statt einer erzwungenen ID.

## SIEM-Index

In dieser Reihenfolge:

1. Zweck und Leser, mit dem Satz, dass die Use Cases der IT-Sicherheit dienen und nicht der Bewertung von Leistung oder
   Verhalten einzelner Personen.
2. Tabelle der Use Cases: ID mit Link, Titel, ATT&CK, Priorität, Status.
3. Prioritäten und ihre Benachrichtigung.
4. Was bei jedem Alarm gilt, sobald mehr als ein Use Case es braucht.
5. Abdeckung: was bewusst nicht erkannt wird, warum, und wer es stattdessen abdeckt. Nur belegte Aussagen.
6. Pflege: wann Schwellen überprüft werden, und dass ein Use Case erst umgesetzt wird, wenn er `abgestimmt` ist.

Was noch nicht geklärt ist, steht im Index als „offen“, nicht als Vermutung.

## Aktuell halten

Liest ein Use Case ein Log-Ereignis, das sich ändert – Feld umbenannt, Grund ergänzt, Level geändert –, dann gehört seine
Seite in dieselbe Änderung. Fällt dir beim Schreiben auf, dass ein bestehender Use Case nicht mehr zum Code passt, melde es.
