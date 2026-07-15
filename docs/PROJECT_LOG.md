# HarmonyGen - Project Log

> Registro cronológico do desenvolvimento do HarmonyGen.

---

# Visão Geral

O HarmonyGen é uma aplicação desktop em Python 3.11 e PySide6 para automatizar a preparação de músicas para o StageTraxx 4.

Entrada:

* arquivo de áudio;
* arquivo de cifra.

Saída prevista:

* arquivo compatível com StageTraxx contendo eventos MIDI para harmonizers.

---

# HG-0001 a HG-0010 - Fundação

Foram definidos:

* estrutura inicial do projeto;
* organização dos exemplos;
* modelos básicos;
* `ImportFactory`;
* primeira versão da GUI;
* `HarmonyEngine`;
* detecção automática de arquivos;
* Drag & Drop;
* primeiro fluxo GUI para Engine.

---

# HG-0011 - Primeiro fluxo funcional

Fluxo executado:

```text
GUI
    ↓
Seleção de arquivos
    ↓
Reconhecimento automático
    ↓
HarmonyEngine
    ↓
Importer
    ↓
Song
```

---

# HG-0012 a HG-0014 - Redesenho do Parser

O parser deixou de ser específico para OnSong e passou a interpretar linhas de forma genérica.

Essa decisão permitiu reutilização futura para ChordPro, TXT e outros formatos.

---

# HG-0015 - Classificação de linhas

Introduzidos:

* `Line`;
* `LineType`;
* `LineClassifier`.

---

# HG-0016 - Tokenização

Implementada a divisão do texto em linhas com preservação da numeração original.

---

# HG-0017 - Eventos Sintáticos

Introduzido `SyntaxEvent`.

O parser deixou de produzir objetos do domínio.

---

# HG-0018 - EventFactory

Criada a `EventFactory` para centralizar criação de `SyntaxEvent`.

---

# HG-0019 - DirectiveParser

Implementada a interpretação de diretivas ChordPro/OnSong.

Exemplos:

* `{title: ...}`
* `{artist: ...}`
* `{soc}`
* `{eoc}`

---

# HG-0020 - MetadataNormalizer

Aliases de metadados passaram a ser carregados de JSON e normalizados em um ponto único.

---

# HG-0021 - Estrutura de Seções

Introduzidos conceitos para seções musicais e transições.

---

# HG-0022 - Builders

Criada a camada de Builders para converter eventos sintáticos em modelos do domínio.

---

# HG-0023 - SongBuilder

Implementado `SongBuilder` com responsabilidades de:

* construir `Song`;
* preencher metadados;
* criar seções;
* distribuir eventos.

---

# HG-0024 a HG-0027 - Consolidação do Parser

Foram feitas refatorações para:

* reduzir acoplamento;
* aumentar cobertura;
* estabilizar o fluxo;
* simplificar a arquitetura.

---

# HG-0028 - SectionType

Introduzido `SectionType` para eliminar strings mágicas no domínio.

---

# HG-0029 - Diretivas Tipadas

Introduzidos:

* `SectionDirective`;
* `SectionAction`;
* `SECTION_DIRECTIVES`.

---

# HG-0030 - Payloads Tipados

Introduzidos:

* `DirectivePayload`;
* `EmptyPayload`.

---

# HG-0031 - Pipeline totalmente tipado

Concluída a migração para payloads fortemente tipados.

Fluxo:

```text
Importer
    ↓
Parser
    ↓
EventFactory
    ↓
SyntaxEvent
    ↓
SongBuilder
    ↓
Song
```

---

# HG-0032 a HG-0048 - Builders e Engine inicial

Foram concluídos:

* `EventHandlerRegistry`;
* `DirectiveEventHandler`;
* `DefaultEventHandler`;
* `SectionFactory`;
* `MetadataUpdater`;
* `SectionTransitionService`;
* `HarmonyEngine`;
* `EngineResult`;
* `EngineSong`;
* `EngineSection`;
* cobertura de testes para builders e Engine.

O `SongBuilder` passou a ser stateless e baseado em handlers.

---

# HG-0049 - Modelo de eventos da Engine

Objetivo:

* desacoplar completamente a `HarmonyEngine` dos eventos produzidos pelo parser.

Entregas:

* `EngineEvent`;
* `EngineChord`;
* `EngineLyric`;
* `EngineEventConverter`;
* `DomainEventConverter`;
* `EngineSection.events` usando `EngineEvent`;
* `Section.events` usando eventos musicais de domínio;
* diretivas removidas de `Section.events`;
* Engine sem dependência de `SyntaxEvent` ou `LineType`.

Fluxo final da HG-0049:

```text
SyntaxEvent
    ↓
DomainEventConverter
    ↓
BaseEvent
    ├── ChordEvent
    └── TextEvent
    ↓
EngineEventConverter
    ↓
EngineEvent
    ├── EngineChord
    └── EngineLyric
```

Validação:

```text
pytest: 94 passed
GUI smoke: OK
```

---

# HG-0050 - Símbolos de acorde analisáveis

Objetivo:

* preparar a Engine para análise harmônica real.

Entregas:

* `ChordSymbol`;
* `ChordSymbolParser`;
* `pitch_class_for`;
* `pitch_class_for_note`;
* `EngineChord.chord`;
* integração do parser de acorde no `EngineEventConverter`.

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

Validação:

```text
pytest: 122 passed
GUI smoke: OK
```

---

# Estado Atual

Arquitetura:

* 🟢 Importers
* 🟢 Parser
* 🟢 Builders
* 🟢 Models
* 🟢 Harmony Engine inicial
* 🟢 Exporters estrutura

Parser:

* 🟢 Tokenizer
* 🟢 LineClassifier
* 🟢 DirectiveParser
* 🟢 MetadataNormalizer
* 🟢 EventFactory
* 🟢 Payloads tipados

Builders:

* 🟢 SongBuilder stateless
* 🟢 EventHandlerRegistry
* 🟢 DomainEventConverter
* 🟢 Construção automática de seções
* 🟢 Metadados

Engine:

* 🟢 EngineSong
* 🟢 EngineSection
* 🟢 EngineEvent
* 🟢 EngineChord
* 🟢 EngineLyric
* 🟢 Engine desacoplada do parser
* 🟢 ChordSymbol
* 🟢 Pitch class de raiz/baixo

Interface:

* 🟢 PySide6
* 🟢 GUI funcional

Testes:

* 🟢 122/122 testes aprovados

---

# Próxima Sprint

## HG-0051

Objetivo sugerido:

* iniciar regras harmônicas usando os acordes analisados.

Primeira etapa sugerida:

* criar um serviço inicial de análise harmônica por seção.
