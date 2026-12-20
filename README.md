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

`adrs-consolidate`, `backlog-from-code-audit` und `mockups` lesen Einstellungen wie Sprache und
Verzeichnisse aus den Regeln, die [charter](https://github.com/elnebuloso/agent-plugin-charter) mit
`/charter:install-rules` installiert. Fehlt die Regel, fragen sie nach.

### Write Documentation – `/werkbank:write-documentation`

Schreibt und überarbeitet Dokumentation nach [Diátaxis](https://diataxis.fr/): Jede Seite ist Tutorial, How-to-Guide,
Referenz oder Erklärung, und jede Aussage ist am Code belegt. Ein Projekt kann mehrere Dokus haben, jede mit eigenem
Namen, Pfad, eigener Audience und Sprache. Ist nicht klar, welche gemeint ist, fragt der Skill. Fehlt die Config, schlägt
er eine vor; ist sie fehlerhaft, bricht er ab, ohne etwas zu schreiben.

Pflicht je Doku sind `path`, `audience` und `language`. Optional sind `instructions` für Vorgaben des Projekts und
`features` für besondere Seitenformen. Bisher gibt es `siem`: SIEM-Use-Cases für IT-Security mit festem Aufbau,
ATT&CK-Zuordnung und eigenem Index.

### Code Audit – `/werkbank:code-audit`

Prüft den bestehenden Code statt eines Diffs, mit dem Blick eines Senior-Entwicklers, der das Projekt
übernehmen müsste, und gemessen an den Regeln des Projekts. Schreibt einen Bericht nach
`docs/audits/` und ändert keine Quelldatei. Umfang als Argument: `/werkbank:code-audit src/api`.

### Backlog from Code Audit – `/werkbank:backlog-from-code-audit`

Macht aus den Befunden eines Audits Aufgaben für Backlog.md: eine je Befund, Fragen als eigene
Aufgaben, vorhandene werden ergänzt statt verdoppelt. Zeigt eine Vorschau und schreibt erst nach
Freigabe. Datei und Meilenstein gehen als Argumente mit.

### Testing Strategy – `/werkbank:testing-strategy`

Misst die Testsuiten eines Projekts und schreibt `.claude/rules/testing-strategy.md`: die günstigste
Prüfung je Art von Änderung, die vollen Suiten erst vor dem Ausliefern. Korrekturen an Tests und
Task-Runner schlägt der Skill nur vor. CI bleibt unverändert, committet wird nichts.

### UX Analysis – `/werkbank:ux-analysis`

Untersucht Bedienbarkeit und Struktur einer Webanwendung als Ganzes und schreibt ein Zielkonzept nach
`docs/ux/`: Probleme, Sitemap, Zweck jeder Seite, Komponenten und ein priorisierter Plan. Ändert
nichts am Projekt. Die visuelle Gestaltung übernimmt `/werkbank:mockups`.

### Mockups – `/werkbank:mockups`

Entwickelt das visuelle Design über klickbare Entwürfe aus reinem HTML und CSS: mehrere Richtungen
nebeneinander, dann die gewählte Schritt für Schritt weiter. Am Ende steht eine Design-Beschreibung.
Eine Seite mit allen Komponenten dient der Kontrolle und kann danach mit den Entwürfen weg.

### ADRs Consolidate – `/werkbank:adrs-consolidate`

Ordnet die ADRs eines Projekts so, dass jede Frage von genau einem ADR beantwortet wird. Teilweise
überholte werden durch neue ersetzt und bleiben als „superseded“ erhalten, gelöscht wird keiner.
Arbeitet in Phasen und holt vor jeder Änderung eine Freigabe ein.
