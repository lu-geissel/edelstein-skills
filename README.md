# Edelstein Skills

Selbstgebaute [Claude](https://claude.ai)-Skills für Marken- und Content-Arbeit. Kostenlos, out-of-the-box nutzbar, keine Interna. Gebaut und gepflegt von [Luis Geißelhardt](https://edelsteinstrategie.de).

Diese Skills laufen in **Claude Code** (als Plugin-Marketplace) und in **claude.ai** (als `.skill`-Upload).

## Skills

| Skill | Was es macht |
|-------|--------------|
| **brand-design-studio** | Extrahiert Markenrichtlinien aus PDF, Website, Bild oder Text und wendet sie auf jedes Output-Format an. |
| **video-script-writer** | Produktionsreife Skripte für animierte Erklär- und Werbevideos über einen 5-Phasen-Workflow. |
| **brand-strategist** | Strukturierte Markenstrategie von Brand Substance über Positionierung bis Messaging, Storytelling und Naming. |
| **voiceprint** | Schreib mit AI in deiner eigenen Stimme: aus 3–20 echten Texten wird ein `VOICE.md`, das jede AI vor dem Schreiben liest. Mit Selbsttest und Anti-Slop-Bannliste. |
| **linkedin-content-creation** | Aus Sprachnotiz, Video oder PDF wird ein fertiger LinkedIn-Post — erst der Winkel, dann der Text, dazwischen deine Freigabe. Enthält zwei Skills: `linkedin-post` (Ablauf) und `linkedin-draft` (Schreib-Engine). |
| **jour-fixe** | Die wöchentliche Meeting-Vorbereitung, erledigt: Quellen ziehen, Vorwoche gegen Ist abgleichen, die Lücke vor dem Termin finden, nach Freigabe das Deck bauen. |
| **session-handoff** | Gibt deinem Projekt ein Gedächtnis, das jeden Kontext-Reset überlebt: was passiert ist, wo du stehst, warum du es so entschieden hast. Bringt den `/handoff`-Command mit. |
| **fable-prompter** | Baut mit Opus 5 den Prompt, den du in Fable 5 abschickst — präzise genug, dass keine Nachfrage-Runden und keine Tokens verloren gehen. |

## Installation

### Claude Code (Plugin-Marketplace)

```
/plugin marketplace add lu-geissel/edelstein-skills
/plugin install voiceprint@edelstein-skills
/plugin install linkedin-content-creation@edelstein-skills
/plugin install jour-fixe@edelstein-skills
/plugin install session-handoff@edelstein-skills
/plugin install fable-prompter@edelstein-skills
/plugin install brand-design-studio@edelstein-skills
/plugin install video-script-writer@edelstein-skills
/plugin install brand-strategist@edelstein-skills
```

Installiere nur, was du brauchst. Die Skills aktivieren sich danach automatisch anhand ihrer Beschreibung, sobald sie zu deiner Aufgabe passen.

### claude.ai

Lade die jeweilige `.skill`-Datei von [labs.edelsteinstrategie.de](https://labs.edelsteinstrategie.de) herunter und lade sie in deinem Claude-Projekt unter **Skills** hoch.

## Was die Skills erwarten

Drei der Skills arbeiten gegen Dateien in deinem Projekt statt nur gegen den Chat-Verlauf. Sie legen nichts ungefragt an — beim ersten Lauf fragen sie und richten die Struktur gemeinsam mit dir ein:

- **linkedin-content-creation** erwartet einen `linkedin/`-Ordner mit `writing-brief.md` (deine Regeln), `gold-posts.md` (deine besten Posts als Referenz) und `posts/`. Fehlt das, läuft der Bootstrap.
- **jour-fixe** liest `jour-fixe.config.md` — dort trägst du deine eigenen Quellen ein (Zeiterfassung, letztes Deck, Task-Board) und wählst das Output-Format.
- **session-handoff** arbeitet mit `status.md`, `log.md` und `decisions.md` im aktuellen Projektordner.

`voiceprint` und `linkedin-content-creation` greifen ineinander: das `VOICE.md` aus voiceprint ist genau das Stimmprofil, das vor jedem Draft gelesen wird.

## Repo-Struktur

```
edelstein-skills/
├── .claude-plugin/
│   └── marketplace.json
├── brand-design-studio/
│   ├── .claude-plugin/plugin.json
│   └── skills/brand-design-studio/   ← SKILL.md + scripts + references
├── video-script-writer/
├── brand-strategist/
├── voiceprint/
├── linkedin-content-creation/
│   └── skills/linkedin-post/ + skills/linkedin-draft/
├── jour-fixe/
├── session-handoff/
│   ├── skills/session-handoff/
│   └── commands/handoff.md
└── fable-prompter/
```

## Lizenz

[MIT](./LICENSE) · Bereitgestellt „as is", ohne Gewähr. Feedback und Issues willkommen.
