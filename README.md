# werkbank

Agent-Plugin für die Softwareentwicklung: Skills und Werkzeuge für die tägliche Arbeit am Code.

## Installation

```bash
claude plugin marketplace add elnebuloso/agent-plugins
claude plugin install werkbank@elnebuloso
```

Update:

```bash
claude plugin marketplace update elnebuloso
claude plugin update werkbank@elnebuloso
```

## Konfiguration

Die Skills passen sich über eine Datei im Projekt-Root an: `.werkbank.yaml`. Jeder Skill liest nur seinen eigenen
Abschnitt unter `skills`.

```yaml
version: 0

skills:
  write-documentation:
    user:
      path: docs/user
      audience: Endbenutzer
      language: DE
      instructions: |
        Wir nutzen mkdocs, beschränke dich auf die wesentlichen Features.
    project:
      path: docs/project
      audience: Developer, Maintainer, Operations, Security
      language: EN
      features:
        siem:
          instructions: |
            Application Owner: team-x
            Priorität hoch: Anruf, mittel: Mail
            Testumgebung: staging
```

## Skills

### Write Documentation – `/werkbank:write-documentation`

Schreibt und überarbeitet Dokumentation nach [Diátaxis](https://diataxis.fr/): Jede Seite ist Tutorial, How-to-Guide,
Referenz oder Erklärung, und jede Aussage ist am Code belegt. Ein Projekt kann mehrere Dokus haben, jede mit eigenem
Namen, Pfad, eigener Audience und Sprache. Ist nicht klar, welche gemeint ist, fragt der Skill. Fehlt die Config, schlägt
er eine vor; ist sie fehlerhaft, bricht er ab, ohne etwas zu schreiben.

Pflicht je Doku sind `path`, `audience` und `language`. Optional sind `instructions` für Vorgaben des Projekts und
`features` für besondere Seitenformen. Bisher gibt es `siem`: SIEM-Use-Cases für IT-Security mit festem Aufbau,
ATT&CK-Zuordnung und eigenem Index.
