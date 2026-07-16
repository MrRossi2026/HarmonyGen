# HarmonyGen - Domain Model

## Objetivo

Este documento descreve os modelos atuais do HarmonyGen até a conclusão da **HG-0060**.

Separações principais:

* Parser interpreta texto.
* Builders convertem sintaxe em domínio.
* Models representam música.
* Harmony Engine cria uma representação própria para processamento musical.
* Exporters gerarão formatos externos.

---

# Fluxo de Dados

```text
Arquivo de cifra
    ↓
Importer
    ↓
Parser
    ↓
SyntaxEvent
    ↓
SongBuilder
    ↓
DomainEventConverter
    ↓
Song
    ↓
HarmonyEngine
    ↓
EngineSong
    ↓
EngineResult
    ↓
EngineExportPayload
```

---

# Parser Model

O parser produz eventos sintáticos.

Classes principais:

* `Line`
* `LineType`
* `SyntaxEvent`
* `DirectivePayload`
* `EmptyPayload`

O parser não conhece `Song`, `Section` ou eventos da Engine.

---

# Domain Model

## Song

Representa uma música completa.

Campos atuais:

```text
metadata: Metadata
sections: list[Section]
```

Propriedade temporária:

```text
events: list[BaseEvent]
```

`events` agrega os eventos das seções para compatibilidade.

---

## Metadata

Representa metadados da música.

Campos atuais incluem:

```text
title
artist
album
composer
lyricist
copyright
key
tempo
capo
time_signature
tags
```

---

## Section

Representa uma região lógica da música.

Campos atuais:

```text
name: SectionType
events: list[BaseEvent]
```

`Section.events` armazena eventos musicais de domínio, não eventos do parser.

---

## SectionType

Enum com os tipos conhecidos de seção.

Exemplos:

```text
ROOT
INTRO
VERSE
PRE_CHORUS
CHORUS
BRIDGE
SOLO
OUTRO
```

---

# Domain Events

## BaseEvent

Classe base para eventos musicais do domínio.

Campos:

```text
source_line
source_column
```

---

## ChordEvent

Representa um acorde extraído da cifra.

Campos:

```text
source_line
source_column
symbol
```

---

## TextEvent

Representa um trecho de letra.

Campos:

```text
source_line
source_column
text
```

---

## SectionEvent

Modelo legado/disponível para marcação de seção.

No fluxo atual, transições de seção são resolvidas pelos builders e não entram em `Section.events`.

---

# Builder Conversion

`DomainEventConverter` converte:

```text
LineType.CHORDS            -> ChordEvent[]
LineType.LYRICS            -> TextEvent
LineType.CHORDS_AND_LYRICS -> ChordEvent/TextEvent[]
```

Eventos não musicais ignorados:

```text
EMPTY
COMMENT
DIRECTIVE
UNKNOWN
```

---

# Engine Model

A Engine usa modelos próprios para não depender diretamente do domínio ou do parser.

## EngineSong

Campos:

```text
metadata: Metadata
sections: list[EngineSection]
harmonizer_config: HarmonizerConfig
harmony_summary: EngineHarmonySummary
```

## EngineHarmonySummary

Resumo harmônico agregado da música.

Campos:

```text
tonal_center
section_count
chord_count
timeline_event_count
diagnostics
timeline
```

Propriedades:

```text
has_diagnostics
warning_count
error_count
has_errors
```

## HarmonizerConfig

Configuração inicial para geração de vozes.

Campos:

```text
enabled
voice_count
midi_channel
base_octave
velocity
preset_name
```

---

## EngineSection

Campos:

```text
name: SectionType
events: list[EngineEvent]
harmony: SectionHarmonyAnalysis
```

---

## EngineEvent

Base dos eventos consumidos pela Engine.

Campos:

```text
source_line
source_column
```

---

## EngineChord

Evento de acorde da Engine com símbolo original e acorde analisado.

Campos:

```text
source_line
source_column
symbol
chord
```

## SectionHarmonyAnalysis

Dados derivados dos acordes de uma seção.

Campos:

```text
chords
tonal_center
root_pitch_classes
bass_pitch_classes
unique_root_pitch_classes
relative_root_intervals
harmonic_degrees
timeline
diagnostics
```

Propriedade:

```text
chord_count
```

## HarmonicTimelineEvent

Representa um evento harmônico ordenado dentro da seção.

Campos:

```text
source_line
source_column
symbol
chord
tonal_center
root_interval
harmonic_degree
voice_notes
```

## HarmonyVoiceNote

Representa uma nota MIDI gerada para uma voz de harmonizer.

Campos:

```text
voice_index
midi_note
velocity
channel
```

## EngineMidiEvent

Evento MIDI inicial produzido pela Engine para exportadores.

Campos:

```text
event_type
channel
note
velocity
source_line
source_column
symbol
voice_index
```

## EngineExportPayload

Contrato final da Engine para exportadores.

Campos:

```text
audio
harmonizer_config
harmony_summary
midi_events
```

Propriedade:

```text
midi_event_count
```

## TonalCenter

Representa o centro tonal usado para normalização harmônica.

Campos:

```text
original
root
accidental
mode
```

Propriedades:

```text
root_name
pitch_class
```

## HarmonyDiagnostic

Representa um aviso ou erro encontrado durante a análise harmônica.

Campos:

```text
severity
code
message
section_name
source_line
source_column
```

`chord` é um `ChordSymbol`.

---

## EngineLyric

Evento de letra da Engine.

Campos:

```text
source_line
source_column
text
```

---

# Engine Conversion

`EngineEventConverter` converte:

```text
ChordEvent -> EngineChord
TextEvent  -> EngineLyric
```

A Engine não conhece:

```text
SyntaxEvent
LineType
DirectivePayload
EmptyPayload
```

---

# Regras Arquiteturais

## Parser

Não importa:

```text
models
builders
engine
gui
exporters
```

## Builders

Podem importar:

```text
parser
events
models
```

Não importam:

```text
engine
gui
exporters
```

## Models e Events

Não importam:

```text
parser
builders
engine
gui
importers
exporters
```

## Harmony Engine

Pode importar:

```text
models
events
engine.models
importers
```

Não importa:

```text
parser
builders
gui
```

---

# Music Model

## ChordSymbol

Representa um acorde analisado.

Campos:

```text
original
root
accidental
quality
extension
alterations
bass
```

Propriedades:

```text
root_name
root_pitch_class
bass_pitch_class
```

## ChordSymbolParser

Converte texto em `ChordSymbol`.

Suporte atual:

```text
C
Am
F#
Bb
Cmaj7
G/B
D/F#
C7#9b13
```

## Pitch Class

Funções atuais:

```text
pitch_class_for
pitch_class_for_note
```

---

# Próxima Evolução

A próxima fase deve usar `EngineExportPayload` para implementar exportadores reais, começando pelo StageTraxx.
