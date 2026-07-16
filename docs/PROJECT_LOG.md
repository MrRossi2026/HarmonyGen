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

# HG-0051 - Análise harmônica inicial por seção

Objetivo:

* começar a usar `EngineChord.chord` para dados harmônicos derivados.

Entregas:

* `SectionHarmonyAnalysis`;
* `HarmonicAnalyzer`;
* `EngineSection.harmony`;
* cálculo de acordes por seção;
* cálculo de pitch classes de raiz;
* cálculo de pitch classes de baixo;
* lista de pitch classes únicas preservando a ordem de ocorrência.

Fluxo adicionado:

```text
EngineSection.events
    ↓
HarmonicAnalyzer
    ↓
SectionHarmonyAnalysis
```

Validação:

```text
pytest: 125 passed
```

---

# HG-0052 - Normalização tonal inicial

Objetivo:

* usar a análise por seção para iniciar normalização tonal.

Entregas:

* `TonalCenter`;
* `TonalCenterParser`;
* resolução do centro tonal a partir de `metadata.key`;
* cálculo de intervalos de raiz relativos à tonalidade;
* cálculo de graus harmônicos cromáticos iniciais.

Fluxo adicionado:

```text
Song.metadata.key
    ↓
TonalCenterParser
    ↓
HarmonicAnalyzer
    ↓
SectionHarmonyAnalysis.relative_root_intervals
    ↓
SectionHarmonyAnalysis.harmonic_degrees
```

Validação parcial:

```text
tests/engine tests/music: 54 passed
```

---

# HG-0053 - Timeline harmônica inicial

Objetivo:

* preservar uma sequência harmônica ordenada por seção para exportações futuras.

Entregas:

* `HarmonicTimelineEvent`;
* `SectionHarmonyAnalysis.timeline`;
* eventos de timeline com posição de origem na cifra;
* eventos de timeline com acorde analisado;
* eventos de timeline com centro tonal, intervalo relativo e grau harmônico quando houver tonalidade.

Fluxo adicionado:

```text
EngineChord[]
    ↓
HarmonicAnalyzer
    ↓
HarmonicTimelineEvent[]
```

Validação:

```text
pytest: 141 passed
```

---

# HG-0054 - Validação harmônica inicial

Objetivo:

* identificar problemas musicais básicos antes da exportação.

Entregas:

* `HarmonyDiagnostic`;
* tonalidade inválida reportada sem derrubar a Engine;
* seções sem acordes sinalizadas como aviso;
* graus harmônicos fora do vocabulário esperado sinalizados como aviso;
* diagnósticos armazenados em `SectionHarmonyAnalysis`.

Fluxo adicionado:

```text
HarmonicAnalyzer
    ↓
HarmonyDiagnostic[]
    ↓
SectionHarmonyAnalysis.diagnostics
```

Validação parcial:

```text
tests/engine tests/music: 58 passed
```

---

# HG-0055 - Resumo harmônico agregado

Objetivo:

* consolidar a análise das seções em um resumo da música.

Entregas:

* `EngineHarmonySummary`;
* `HarmonySummaryBuilder`;
* `EngineSong.harmony_summary`;
* agregação de contagem de seções;
* agregação de contagem de acordes;
* agregação da timeline harmônica;
* agregação dos diagnósticos harmônicos.

Fluxo adicionado:

```text
EngineSection.harmony[]
    ↓
HarmonySummaryBuilder
    ↓
EngineSong.harmony_summary
```

Validação:

```text
pytest: 145 passed
```

---

# HG-0056 - Preparação para exportação debug

Objetivo:

* expor a análise harmônica em formato serializável para inspeção.

Entregas:

* `DebugJsonExporter`;
* serialização de metadados;
* serialização de seções;
* serialização de análise harmônica;
* serialização de timeline;
* serialização de diagnósticos.

Validação:

```text
pytest: 162 passed
```

---

# HG-0057 - Validações harmônicas refinadas

Objetivo:

* tornar diagnósticos mais úteis antes da exportação.

Entregas:

* diagnóstico de tonalidade ausente em seções com acordes;
* contagem de avisos no resumo harmônico;
* contagem de erros no resumo harmônico;
* flag `has_errors`.

---

# HG-0058 - Configuração inicial de harmonizer

Objetivo:

* parametrizar a geração inicial de vozes.

Entregas:

* `HarmonizerConfig`;
* configuração de número de vozes;
* configuração de canal MIDI;
* configuração de oitava base;
* configuração de velocity;
* validação dos limites da configuração.

---

# HG-0059 - Voice leading inicial

Objetivo:

* gerar vozes MIDI iniciais a partir da timeline harmônica.

Entregas:

* `HarmonyVoiceNote`;
* `VoiceLeadingService`;
* notas por evento harmônico;
* suporte a tríades maiores, menores, diminutas, aumentadas e suspensas;
* movimento simples para manter notas próximas entre acordes.

Fluxo adicionado:

```text
HarmonicTimelineEvent
    ↓
VoiceLeadingService
    ↓
HarmonyVoiceNote[]
```

---

# HG-0060 - Contrato final Engine -> Exporters/MIDI

Objetivo:

* consolidar a saída da Engine para exportadores e geração MIDI.

Entregas:

* `EngineMidiEvent`;
* `EngineExportPayload`;
* `ExportPayloadBuilder`;
* `EngineResult.export_payload`;
* geração inicial de eventos MIDI `note_on`;
* debug JSON incluindo payload e eventos MIDI.

Fluxo final da Engine:

```text
HarmonyEngine
    ↓
EngineSong
    ↓
EngineHarmonySummary
    ↓
EngineExportPayload
    ↓
Exporters
```

Validação:

```text
ruff: passed
pytest: 162 passed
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
* 🟢 Harmony Engine concluída até contrato de exportação
* 🟢 Exporter debug JSON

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
* 🟢 Análise harmônica por seção
* 🟢 Timeline harmônica
* 🟢 Diagnósticos
* 🟢 Resumo harmônico
* 🟢 Configuração de harmonizer
* 🟢 Voice leading inicial
* 🟢 Payload final para exportadores

Interface:

* 🟢 PySide6
* 🟢 GUI funcional

Testes:

* 🟢 162/162 testes aprovados

---

# Próxima Sprint

## HG-0061

Objetivo sugerido:

* iniciar exportação StageTraxx a partir do payload da Engine.

Primeira etapa sugerida:

* mapear `EngineMidiEvent` para o formato de saída escolhido.
