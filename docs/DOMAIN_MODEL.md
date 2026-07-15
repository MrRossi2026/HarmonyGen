# HarmonyGen - Domain Model

## Objetivo

Este documento descreve os modelos atuais do HarmonyGen até a conclusão da **HG-0050**.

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
```

---

## EngineSection

Campos:

```text
name: SectionType
events: list[EngineEvent]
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

HG-0051 deverá iniciar o uso harmônico de `ChordSymbol` dentro da Engine.
