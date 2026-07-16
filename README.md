# HarmonyGen

> Automatically generate StageTraxx 4 harmony data from audio and chord charts.

HarmonyGen is a desktop application written in Python 3.11 and PySide6. It transforms an audio file and a chord chart into a structured musical model, which will later be used to generate MIDI events for live harmonizers.

The project emphasizes layered architecture, strong typing, automated testing, and incremental development.

---

# Current Status

🚧 **Pre-Alpha**

Current sprint state: **HG-0060 completed**.

## Completed

### Architecture

* ✅ Layered architecture
* ✅ Parser isolated from domain models
* ✅ Builders isolated from GUI/importers/exporters
* ✅ Domain models
* ✅ First Harmony Engine model layer
* ✅ Engine decoupled from parser events
* ✅ Exporters structure
* ✅ Initial harmonic analysis by section
* ✅ Initial tonal normalization
* ✅ Initial harmonic timeline
* ✅ Initial harmonic diagnostics
* ✅ Aggregated harmonic summary
* ✅ Debug JSON exporter
* ✅ Harmonizer configuration
* ✅ Initial voice leading
* ✅ Engine export payload
* ✅ Initial MIDI event contract

### Parser

* ✅ Tokenizer
* ✅ LineClassifier
* ✅ ChordGrammar
* ✅ DirectiveParser
* ✅ MetadataNormalizer
* ✅ EventFactory
* ✅ Typed payloads
* ✅ SyntaxEvent pipeline

### Builders

* ✅ Stateless SongBuilder
* ✅ EventHandlerRegistry
* ✅ DirectiveEventHandler
* ✅ DefaultEventHandler
* ✅ DomainEventConverter
* ✅ SectionFactory
* ✅ MetadataUpdater
* ✅ SectionTransitionService

### Domain

* ✅ Song
* ✅ Metadata
* ✅ Section
* ✅ SectionType
* ✅ BaseEvent
* ✅ ChordEvent
* ✅ TextEvent

### Engine

* ✅ HarmonyEngine
* ✅ EngineResult
* ✅ EngineSong
* ✅ EngineSection
* ✅ EngineEvent
* ✅ EngineChord
* ✅ EngineLyric
* ✅ EngineEventConverter
* ✅ Parsed chord symbols
* ✅ Root and bass pitch classes
* ✅ Section harmonic analysis
* ✅ Tonal center parsing
* ✅ Relative harmonic intervals
* ✅ Initial harmonic degrees
* ✅ Harmonic timeline events
* ✅ Harmonic diagnostics
* ✅ Song-level harmonic summary
* ✅ HarmonizerConfig
* ✅ HarmonyVoiceNote
* ✅ EngineMidiEvent
* ✅ EngineExportPayload
* ✅ Debug JSON export

### Desktop Application

* ✅ PySide6 GUI
* ✅ Drag & Drop
* ✅ Automatic file detection
* ✅ GUI smoke test passing

### Testing

* ✅ Automated test suite
* ✅ Parser tests
* ✅ Builder tests
* ✅ Engine tests
* ✅ Current status: `162 passed`

---

# Current Pipeline

```text
GUI
    ↓
Importers
    ↓
Parser
    ↓
SyntaxEvent
    ↓
SongBuilder
    ↓
EventHandlerRegistry
    ↓
DomainEventConverter
    ↓
Models
    └── Song / Section / Metadata / SectionType / BaseEvent
    ↓
HarmonyEngine
    ↓
EngineSong
    ├── Metadata
    ├── HarmonizerConfig
    ├── EngineHarmonySummary
    └── EngineSection
            ├── SectionType
            ├── SectionHarmonyAnalysis
            │       └── HarmonicTimelineEvent[]
            └── EngineEvent[]
                    ├── EngineChord
                    └── EngineLyric
    ↓
EngineResult
    └── EngineExportPayload
            └── EngineMidiEvent[]
    ↓
Exporters
    └── DebugJsonExporter
```

The Engine does not depend on parser objects such as `SyntaxEvent` or `LineType`.

---

# Project Structure

```text
src/
└── harmonygen/
    ├── builders/
    ├── engine/
    ├── events/
    ├── exporters/
    ├── gui/
    ├── importers/
    ├── models/
    ├── parser/
    ├── resources/
    └── services/

tests/
docs/
examples/
```

---

# Requirements

* Python 3.11+
* PySide6
* pytest

---

# Installation

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

---

# Running

```bash
python -m harmonygen
```

---

# Running Tests

```bash
pytest
```

Current status:

```text
162 passed
```

---

# Documentation

Project documentation is located in:

```text
docs/
├── ARCHITECTURE.md
├── DECISIONS.md
├── DOMAIN_MODEL.md
├── PROJECT_LOG.md
├── ROADMAP.md
└── SPECIFICATIONS.md
```
