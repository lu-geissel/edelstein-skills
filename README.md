# Edelstein Skills

Selbstgebaute [Claude](https://claude.ai)-Skills für Marken- und Content-Arbeit. Kostenlos, out-of-the-box nutzbar, keine Interna. Gebaut und gepflegt von [Luis Geißelhardt](https://edelsteinstrategie.de).

Diese Skills laufen in **Claude Code** (als Plugin-Marketplace) und in **claude.ai** (als `.skill`-Upload).

## Skills

| Skill | Was es macht |
|-------|--------------|
| **brand-design-studio** | Extrahiert Markenrichtlinien aus PDF, Website, Bild oder Text und wendet sie auf jedes Output-Format an. |
| **video-script-writer** | Produktionsreife Skripte für animierte Erklär- und Werbevideos über einen 5-Phasen-Workflow. |
| **brand-strategist** | Strukturierte Markenstrategie von Brand Substance über Positionierung bis Messaging, Storytelling und Naming. |

## Installation

### Claude Code (Plugin-Marketplace)

```
/plugin marketplace add luisgeissel/edelstein-skills
/plugin install brand-design-studio@edelstein-skills
/plugin install video-script-writer@edelstein-skills
/plugin install brand-strategist@edelstein-skills
```

Installiere nur, was du brauchst. Die Skills aktivieren sich danach automatisch anhand ihrer Beschreibung, sobald sie zu deiner Aufgabe passen.

### claude.ai

Lade die jeweilige `.skill`-Datei von [edelsteinstrategie.de/skills](https://edelsteinstrategie.de/skills) herunter und lade sie in deinem Claude-Projekt unter **Skills** hoch.

## Repo-Struktur

```
edelstein-skills/
├── .claude-plugin/
│   └── marketplace.json
├── brand-design-studio/
│   ├── .claude-plugin/plugin.json
│   └── skills/brand-design-studio/   ← SKILL.md + scripts + references
├── video-script-writer/
│   ├── .claude-plugin/plugin.json
│   └── skills/video-script-writer/
└── brand-strategist/
    ├── .claude-plugin/plugin.json
    └── skills/brand-strategist/
```

## Lizenz

[MIT](./LICENSE) · Bereitgestellt „as is", ohne Gewähr. Feedback und Issues willkommen.
