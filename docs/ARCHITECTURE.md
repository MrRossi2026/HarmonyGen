# HarmonyGen - Architecture

## Objetivo

O HarmonyGen automatiza a preparação de músicas para o StageTraxx 4.

Entrada:

* arquivo de áudio;
* arquivo de cifra.

Saída prevista:

* arquivo compatível com StageTraxx contendo eventos MIDI para controlar harmonizers.

---

# Estado Atual

Sprint atual concluída: **HG-0050**.

O projeto possui:

* parser estável;
* pipeline tipado;
* `SongBuilder` stateless;
* builders com handlers;
* modelos de domínio separados do parser;
* primeira camada da Engine separada dos modelos de domínio;
* Engine desacoplada dos eventos do parser;
* acordes da Engine carregando símbolo analisado;
* GUI funcional;
* testes automatizados verdes.

---

# Arquitetura em Camadas

```text
GUI (PySide6)
        │
        ▼
    Importers
        │
        ▼
      Parser
        │
        ▼
     Builders
        │
        ▼
      Models
        │
        ▼
Harmony Engine
        │
        ▼
    Exporters
        │
        ▼
   StageTraxx 4
```

Cada camada possui responsabilidade única.

---

# Pipeline Atual

```text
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
    ├── Song
    ├── Section
    ├── Metadata
    ├── SectionType
    └── BaseEvent[]
            ├── ChordEvent
            └── TextEvent
    ↓
HarmonyEngine
    ↓
EngineSong
    ├── Metadata
    └── EngineSection
            ├── SectionType
            └── EngineEvent[]
                    ├── EngineChord
                    └── EngineLyric
    ↓
EngineResult
    ↓
Exporters
```

---

# Parser

Responsabilidade: interpretar texto e produzir eventos sintáticos.

```text
Texto
   ↓
Tokenizer
   ↓
LineClassifier
   ↓
DirectiveParser
   ↓
MetadataNormalizer
   ↓
EventFactory
   ↓
SyntaxEvent
```

O parser não cria modelos de domínio.

---

# Builders

Responsabilidade: converter `SyntaxEvent` em modelos de domínio.

Componentes atuais:

* `SongBuilder`
* `EventHandlerRegistry`
* `DirectiveEventHandler`
* `DefaultEventHandler`
* `DomainEventConverter`
* `SectionFactory`
* `MetadataUpdater`
* `SectionTransitionService`

Regras atuais:

* diretivas atualizam metadados ou seções;
* diretivas não entram em `Section.events`;
* eventos musicais viram `ChordEvent` ou `TextEvent`;
* `SongBuilder` permanece stateless.

---

# Models

Responsabilidade: representar o domínio musical.

Modelos atuais:

* `Song`
* `Metadata`
* `Section`
* `SectionType`
* `BaseEvent`
* `ChordEvent`
* `TextEvent`
* `SectionEvent`

Os modelos não conhecem GUI, importadores, exportadores ou Engine.

---

# Harmony Engine

Responsabilidade: preparar a representação intermediária que será usada para análise harmônica e exportação.

Modelos atuais da Engine:

* `EngineResult`
* `EngineSong`
* `EngineSection`
* `EngineEvent`
* `EngineChord`
* `EngineLyric`
* `ChordSymbol`

Serviços atuais:

* `HarmonyEngine`
* `EngineEventConverter`
* `ChordSymbolParser`

Regra importante:

* a Engine não depende de `SyntaxEvent`, `LineType` ou qualquer objeto do parser.

---

# GUI

A interface é construída com PySide6.

Recursos atuais:

* janela principal;
* seleção de arquivos;
* Drag & Drop;
* detecção automática de áudio/cifra;
* chamada centralizada via `HarmonyEngine`.

---

# Validação Atual

```text
pytest: 122 passed
GUI: smoke test offscreen OK
```
