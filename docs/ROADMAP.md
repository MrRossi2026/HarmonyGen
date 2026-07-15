# HarmonyGen - Roadmap

> Planejamento de desenvolvimento do HarmonyGen.

---

# Status Geral

## Concluído até HG-0050

### Infraestrutura

* [x] Estrutura inicial do projeto
* [x] Ambiente Python 3.11
* [x] PySide6
* [x] Pytest
* [x] Documentação base

### Arquitetura

* [x] Arquitetura em camadas
* [x] Separação entre GUI e Engine
* [x] Separação entre Parser, Builders e Models
* [x] Pipeline tipado
* [x] `SongBuilder` stateless
* [x] Builders com handlers
* [x] Engine desacoplada dos eventos do parser

### Parser

* [x] Tokenizer
* [x] Line
* [x] LineType
* [x] ChordGrammar
* [x] LineClassifier
* [x] DirectiveParser
* [x] MetadataNormalizer
* [x] EventFactory
* [x] SyntaxEvent
* [x] DirectivePayload
* [x] EmptyPayload

### Builders

* [x] SongBuilder
* [x] EventHandlerRegistry
* [x] DirectiveEventHandler
* [x] DefaultEventHandler
* [x] DomainEventConverter
* [x] SectionFactory
* [x] MetadataUpdater
* [x] SectionTransitionService

### Domain Model

* [x] Song
* [x] Metadata
* [x] Section
* [x] SectionType
* [x] BaseEvent
* [x] ChordEvent
* [x] TextEvent

### Harmony Engine

* [x] HarmonyEngine
* [x] EngineResult
* [x] EngineSong
* [x] EngineSection
* [x] EngineEvent
* [x] EngineChord
* [x] EngineLyric
* [x] EngineEventConverter
* [x] ChordSymbol
* [x] ChordSymbolParser
* [x] Pitch class de raiz e baixo

### Interface

* [x] GUI em PySide6
* [x] Drag & Drop
* [x] Seleção de arquivos
* [x] Detecção automática de arquivos
* [x] Chamada via HarmonyEngine

### Testes

* [x] Parser
* [x] Builders
* [x] Services
* [x] Models
* [x] Harmony Engine
* [x] Smoke test da GUI

Estado atual:

```text
pytest: 122 passed
GUI smoke: OK
```

---

# Próxima Sprint

## HG-0051 - Usar acordes analisados na Engine

Objetivo inicial:

* iniciar regras harmônicas usando `EngineChord.chord`.

Primeiras entregas sugeridas:

* [ ] criar serviço inicial de análise harmônica;
* [ ] calcular dados derivados por seção;
* [ ] preparar normalização tonal;
* [ ] manter pytest verde e GUI funcionando.

---

# Em Desenvolvimento Futuro

## Parser

* [ ] Melhorar payloads musicais específicos se necessário
* [ ] Identificar tablaturas
* [ ] Identificar diretivas MIDI
* [ ] Identificar marcações de repetição
* [ ] Identificar marcações de ensaio

## Domain Model

Possíveis entidades futuras:

* [ ] Chord
* [ ] Lyric
* [ ] Measure
* [ ] Annotation
* [ ] Marker
* [ ] TimelineEvent

## Harmony Engine

* [ ] Normalização de acordes
* [ ] Detecção de tonalidade
* [ ] Graus harmônicos
* [ ] Validação da música
* [ ] Voice Leading
* [ ] Geração automática das vozes
* [ ] Configuração por harmonizer
* [ ] Configuração do número de vozes

## Alinhamento

* [ ] Integração com WhisperX
* [ ] Alinhamento palavra por tempo
* [ ] Ajuste fino da timeline
* [ ] Exportação da timeline

## MIDI

* [ ] Program Change
* [ ] Control Change
* [ ] Note On
* [ ] Note Off
* [ ] Banco de presets
* [ ] Geração completa dos eventos MIDI

## Exportadores

* [ ] StageTraxx 4
* [ ] MIDI File
* [ ] JSON
* [ ] Debug
* [ ] XML

## Interface

* [ ] Barra de progresso
* [ ] Painel de resumo
* [ ] Log visual
* [ ] Configurações
* [ ] Tema claro
* [ ] Tema escuro
* [ ] Preferências

---

# Marcos

## Versão 0.1

Objetivo:

* importar arquivos;
* interpretar a cifra;
* construir o modelo de domínio;
* preparar modelos iniciais da Engine.

## Versão 0.3

Objetivo:

* análise harmônica funcional;
* geração da timeline harmônica.

## Versão 0.5

Objetivo:

* geração de arquivos StageTraxx funcionais.

## Versão 0.8

Objetivo:

* alinhamento automático utilizando WhisperX;
* geração automática dos eventos MIDI.

## Versão 1.0

Objetivo:

```text
Selecionar arquivos
    ↓
Analisar
    ↓
Construir modelo
    ↓
Gerar timeline
    ↓
Gerar eventos MIDI
    ↓
Exportar StageTraxx
```

Sem intervenção manual.
