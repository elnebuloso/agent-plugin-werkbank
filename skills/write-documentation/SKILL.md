---
name: write-documentation
description: >-
  Schreibt und überarbeitet Projektdokumentation nach Diátaxis – Tutorials, How-to-Guides, Referenz und Erklärung –
  passend zur Audience, zur Sprache und zum Pfad aus der `.werkbank.yaml` des Projekts, auf Wunsch auch
  SIEM-Use-Cases für IT-Security. Nutze diesen Skill, sobald jemand Doku schreiben, ergänzen, aktualisieren,
  aufräumen oder umbauen will: „dokumentier das Feature“, „schreib eine Anleitung für …“, „die Doku ist veraltet“,
  „Handbuchseite“, „Betriebsdoku“, „Runbook“, „Referenz der Config-Werte“, „SIEM-Use-Case“, „write docs for …“ –
  auch wenn weder Diátaxis noch die Config erwähnt wird. NICHT für Code-Kommentare und Docstrings, README,
  CHANGELOG, Release Notes, ADRs, Commit- oder PR-Texte, CLAUDE.md und auch nicht, um Doku nur zu lesen oder
  zusammenzufassen.
---

# Dokumentation schreiben

Ein Projekt kann mehrere Dokus haben, zum Beispiel eine für Endbenutzer und eine für Betrieb und Security. Sie
unterscheiden sich in Audience, Sprache und Ort, folgen aber alle demselben Standard:
[Diátaxis](https://diataxis.fr/). Jede Seite dient genau einem von vier Bedürfnissen. Was nur für ein Projekt gilt,
steht in dessen Config, nie in diesem Skill.

## 1. Config laden

Die Config liegt in `<Projekt-Root>/.werkbank.yaml`. Lies genau diese Datei; ähnlich benannte Dateien an anderen Orten
gehören nicht dazu. Das Projekt-Root ist das Git-Root, ohne Git das Arbeitsverzeichnis.

```yaml
version: 0
skills:
  write-documentation:
    user:                      # Name der Doku, frei wählbar
      path: docs/user          # Pflicht: Verzeichnis, relativ zum Projekt-Root
      audience: Endbenutzer    # Pflicht: für wen geschrieben wird
      language: DE             # Pflicht: Sprache aller Seiten
      instructions: |          # optional: Vorgaben des Projekts
        Wir nutzen mkdocs.
    project:
      path: docs/project
      audience: Developer, Operations, Security
      language: EN
      features:                # optional: besondere Seitenformen
        siem:
          instructions: |      # optional: Vorgaben nur für dieses Feature
            Application Owner: team-x
```

**Datei oder Abschnitt `write-documentation` fehlt:** Biete an, die Config anzulegen. Leite aus dem Projekt einen
Vorschlag für Pfad, Audience und Sprache ab, zeige den fertigen YAML-Entwurf und frage, ob er so passt. Schreibe die
Datei und die Doku erst nach dem Ja. Vorhandene Abschnitte anderer Skills bleiben dabei unverändert.

**Datei ist da:** Prüfe sie, bevor du etwas schreibst. Abschnitte anderer Skills gehen dich nichts an.

- `version` ist `0`, und es gibt mindestens eine Doku.
- Jede Doku hat `path`, `audience` und `language`, alle nicht leer.
- Es gibt keine anderen Schlüssel als `path`, `audience`, `language`, `instructions` und `features`.
- `path` ist relativ und bleibt im Projekt. Kein Pfad zweier Dokus ist gleich oder liegt im anderen.
- `features` ist eine Zuordnung und enthält nur bekannte Features: `siem`. Jedes ist leer oder hat nur `instructions`.

Scheitert die Prüfung, hör auf: keine Datei schreiben, auch die Config nicht. Nenne jeden Fehler mit Stelle und
passender Korrektur. Ein geratener Pfad oder ein überlesener Tippfehler brächte Seiten an den falschen Ort oder vor
die falschen Leser.

`instructions` gelten für den ganzen Lauf und ergänzen diesen Skill. Widersprechen sie `path`, der Belegpflicht
(Schritt 4) oder „eine Seite, ein Typ“ (Schritt 5), nenne den Widerspruch und hör auf, bevor du schreibst.

## 2. Doku wählen

- Nur eine Doku in der Config: Nimm sie.
- Der Auftrag nennt eine Doku, ihre Audience oder eine Seite unter ihrem `path`: Nimm diese.
- Sonst frage, welche gemeint ist. Liste dazu alle mit Name, Audience und Pfad auf, und biete auch „mehrere“ an, wenn
  das Thema mehrere betrifft. Ein Thema allein entscheidet nicht: „Dokumentier den Login“ kann die Bedienung meinen
  oder den Aufbau. Schreibe nichts, bevor die Antwort da ist.

Nenne die gewählte Doku, bevor du weiterarbeitest. Sind es mehrere, durchläufst du die Schritte 3 bis 7 je Doku und
schreibst für jede Audience eigene Seiten. Dieselbe Seite übersetzt oder kopiert hilft meist keiner von beiden.

## 3. Auftrag klären

- **Worum geht es:** welches Feature, welche Aufgabe, welcher Begriff.
- **Für wen genau:** `audience` sagt dir, was der Leser schon weiß, welche Wörter er benutzt und was ihn angeht.
  Endbenutzer brauchen Oberfläche und Ergebnis, keine Interna. Entwickler brauchen Aufbau und Schnittstellen, Betrieb
  braucht Konfiguration, Symptome und Rückwege, Security braucht Vertrauensgrenzen und Nachweise. Nennt `audience`
  mehrere Gruppen, wähle je Seite die, der sie dient.
- **Was es schon gibt:** Lies den Index und jede Seite unter `path`, die das Thema berührt. Gibt es eine Seite dazu,
  überarbeite sie, statt eine zweite anzulegen. Übernimm Ton, Begriffe und Aufbau der vorhandenen Seiten, soweit sie
  diesen Regeln nicht widersprechen.
- **Was anderswo steht:** Doku außerhalb von `path`, etwa Entscheidungen oder eine andere Doku, liefert Themen und
  Begriffe, aber keine Belege.

Frage nur nach, wenn zwei Lesarten zu verschiedenen Seiten führen würden. Sonst nenne deine Annahme und arbeite weiter.

## 4. Fakten belegen

Beschreibe, was das Projekt tut, nicht was jemand darüber gesagt hat. Belege Verhalten, Werte, Grenzen, Befehle und
Fehlermeldungen an Code, Tests, Schemas, Konfiguration, Build- und Deployment-Dateien. Was sich nicht belegen lässt,
kommt nicht auf die Seite, sondern als offene Frage in den Abschluss. Das gilt auch für Aussagen im Auftrag.

- Eine Beschriftung, ein gespeicherter Wert oder ein Kommentar belegt nicht, dass etwas wirkt. Ein Kennwortfeld zeigt, dass
  man ein Kennwort setzen kann, nicht, dass es geprüft wird. Findest du die Stelle nicht, die die Wirkung herstellt, lass
  die Wirkung weg. Braucht der Leser sie, etwa weil er sich auf einen Schutz verlässt, steht dort ein sichtbarer Hinweis,
  dass sie noch nicht bestätigt ist. Der Abschluss allein genügt nicht, denn den sieht der Leser der Seite nie.
- Widerspricht der Code der bestehenden Doku, gilt der Code. Melde den Widerspruch mit Fundstelle.
- Befehle einer Anleitung führst du aus oder vollziehst sie am Code nach. Was eine laufende Umgebung verändert, führst
  du nicht aus. Melde am Ende, was nicht ausgeführt wurde.
- Keine Secrets und keine Daten echter Personen, auch nicht als Beispiel. Schreibe, woher ein Secret kommt, nicht
  seinen Wert.

## 5. Typ bestimmen und schreiben

Lies [references/diataxis.md](references/diataxis.md), bevor du schreibst. Dort stehen die Regeln je Typ und die
Tests für Zweifelsfälle. Der Kompass:

|                       | für den, der **lernt** | für den, der **arbeitet** |
|-----------------------|------------------------|---------------------------|
| leitet **Handeln** an | Tutorial               | How-to-Guide              |
| vermittelt **Wissen** | Erklärung              | Referenz                  |

- Eine Seite hat einen Typ. Braucht ein Inhalt zwei, werden es zwei Seiten, die aufeinander verlinken.
- Schreibe die Seiten, die der Auftrag braucht, nicht alle vier Typen. Leere Seiten und Platzhalter helfen niemandem.
  Fehlt ein anderer Typ, schlage ihn im Abschluss vor.
- Fragt der Auftrag nach mehr als einem Bedürfnis, beantworte jedes. „Warum ist das so, und welche Grenzen gibt es?“ ergibt
  eine Erklärung und eine Referenz mit den Werten. Ein Verweis auf eine andere Doku genügt nur, wenn dieser Leser die
  Antwort dort vollständig und an einer Stelle findet.
- Vermischt eine bestehende Seite Typen, trenne sie nur, soweit der Auftrag sie betrifft. Dabei geht kein richtiger
  Inhalt verloren: Er zieht um, und die alte Stelle verlinkt ihn. Den Rest meldest du.

**Features** sind besondere Seitenformen mit eigenen Regeln. Lies die Datei nur, wenn der Auftrag das Feature betrifft
und die gewählte Doku es aktiviert:

| Feature | Für | Regeln |
|---|---|---|
| `siem` | SIEM-Use-Cases, Erkennungsregeln, Alarme für IT-Security | [references/siem.md](references/siem.md) |

Verlangt der Auftrag eine solche Seite für eine Doku ohne das Feature, schreibe sie nicht als gewöhnliche Seite. Sag,
welche Doku das Feature hat oder wie man es in der Config aktiviert.

## 6. Ablegen

- Schreibe und ändere nur Dateien unter `path` und nur in `language`. Fehlt das Verzeichnis, lege es an. Verlangt die
  Seite eine Änderung außerhalb, etwa an der Navigation in `mkdocs.yml`, mache sie nur, wenn `instructions` oder der
  Auftrag sie vorsehen; sonst melde sie.
- Dateinamen: kleingeschrieben, Wörter mit `-` verbunden, in `language`, Endung `.md`. Folgen vorhandene Seiten einem
  anderen Muster, folge diesem.
- Gliedere nach Themen des Lesers. Die vier Typen sind keine Pflichtordner.
- `<path>/index.md` ist der Einstieg. Er verlinkt jede Seite mit einem Halbsatz, was der Leser dort findet, und ihrem
  Typ. Passe ihn im selben Durchgang an, wenn du Seiten anlegst, umbenennst oder löschst.
- Links zwischen Seiten sind relativ und zeigen auf vorhandene Dateien.

## 7. Prüfen und abschließen

Lies jede geschriebene Seite noch einmal aus Sicht ihres Lesers und prüfe:

- Hat sie einen Typ, und dient jeder Absatz ihm?
- Kommt der Leser mit dem aus, was er nach `audience` weiß?
- Ist jede Aussage belegt, und enthält sie kein Secret?
- Stimmen Sprache, Links und Index, und liegt nichts außerhalb von `path`?
- Sind die Prüfungen aus `instructions` ohne Befund gelaufen?

Nenne dann kurz, und lass weg, was nicht vorkam:

- die Doku und jede geänderte Seite mit Typ,
- offene Fragen und Annahmen,
- Widersprüche zur bestehenden Doku, mit Fundstelle,
- Befehle, die du nicht ausgeführt hast,
- fehlende Seiten und Schwächen des Produkts, die beim Schreiben aufgefallen sind.
