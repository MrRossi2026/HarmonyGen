# HarmonyGen - Roadmap

> Planejamento de desenvolvimento do HarmonyGen.

---

# Status Geral

## Concluído até HG-0060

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
* [x] TonalCenter
* [x] TonalCenterParser
* [x] HarmonicAnalyzer
* [x] Análise harmônica inicial por seção
* [x] Normalização tonal inicial
* [x] Intervalos relativos à tonalidade
* [x] Graus harmônicos iniciais
* [x] Timeline harmônica inicial por seção
* [x] HarmonyDiagnostic
* [x] Validação harmônica inicial
* [x] EngineHarmonySummary
* [x] Resumo harmônico agregado por música
* [x] HarmonizerConfig
* [x] HarmonyVoiceNote
* [x] VoiceLeadingService
* [x] EngineMidiEvent
* [x] EngineExportPayload
* [x] Contrato final Engine -> Exporters/MIDI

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
pytest: 162 passed
GUI smoke: OK
```

---

# Próxima Sprint

## HG-0061 - Exportador StageTraxx inicial

Objetivo inicial:

* começar a transformar o payload da Engine em saída StageTraxx.

Primeiras entregas sugeridas:

* [ ] definir formato alvo inicial do StageTraxx;
* [ ] mapear `EngineMidiEvent` para o formato de saída;
* [ ] exportar arquivo inicial com eventos de harmonizer;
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

* [x] Normalização de acordes
* [x] Detecção de tonalidade inicial
* [x] Graus harmônicos
* [x] Validação da música
* [x] Voice Leading inicial
* [x] Geração automática das vozes
* [x] Configuração por harmonizer
* [x] Configuração do número de vozes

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

* [x] Debug JSON
* [ ] StageTraxx 4
* [ ] MIDI File
* [ ] JSON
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

Status:

* concluída na HG-0060.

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
