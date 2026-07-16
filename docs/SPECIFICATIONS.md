# HarmonyGen - Functional Specification

**Versão:** 0.4  
**Estado:** HG-0060 concluída

---

# 1. Objetivo

O HarmonyGen é uma aplicação desktop destinada à geração automática de arquivos compatíveis com StageTraxx 4 a partir de:

* um arquivo de áudio;
* um arquivo de cifra.

O objetivo é eliminar o processo manual de criação de eventos MIDI para harmonizers durante apresentações ao vivo.

---

# 2. Público-alvo

* Músicos;
* Cantores;
* artistas solo;
* bandas;
* usuários do StageTraxx;
* usuários de harmonizers MIDI.

---

# 3. Fluxo Principal

Fluxo previsto para o usuário:

1. Selecionar ou arrastar arquivos.
2. O sistema identifica áudio e cifra.
3. O usuário clica em **GERAR**.
4. O HarmonyGen processa a música.
5. O sistema gera os arquivos de saída.

---

# 4. Arquivos de Entrada

## Áudio

Formatos previstos:

* mp3
* wav
* flac
* m4a
* aiff
* ogg
* aac

## Cifra

Formatos previstos:

* OnSong
* ChordPro
* pro
* cho
* chopro
* crd
* txt

---

# 5. Identificação Automática

O sistema deve identificar automaticamente:

* arquivo de áudio;
* arquivo de cifra.

Entradas possíveis:

* Drag & Drop;
* seleção manual.

---

# 6. Pipeline de Processamento

```text
Arquivos
    ↓
Importers
    ↓
Parser
    ↓
SyntaxEvent
    ↓
Builders
    ↓
Models
    ↓
Harmony Engine
    ↓
Exporters
    ↓
Arquivo StageTraxx
```

---

# 7. Parser

Responsabilidade: converter texto em eventos sintáticos tipados.

Fluxo:

```text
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

O parser não conhece o domínio.

---

# 8. Builders

Responsabilidade: converter `SyntaxEvent` em `Song`.

Componentes atuais:

* `SongBuilder`
* `EventHandlerRegistry`
* `DirectiveEventHandler`
* `DefaultEventHandler`
* `DomainEventConverter`
* `SectionFactory`
* `MetadataUpdater`
* `SectionTransitionService`

O `SongBuilder` deve:

* permanecer stateless;
* preencher metadados;
* criar seções;
* converter eventos musicais para `BaseEvent`;
* não armazenar diretivas como eventos musicais.

---

# 9. Domain Model

Entidades atuais:

* `Song`
* `Metadata`
* `Section`
* `SectionType`
* `BaseEvent`
* `ChordEvent`
* `TextEvent`

`Section.events` deve conter eventos musicais do domínio.

---

# 10. Harmony Engine

Responsabilidade atual:

* carregar música via importador;
* receber `Song`;
* converter seções e eventos de domínio para modelos da Engine;
* calcular análise harmônica inicial por seção;
* normalizar acordes em relação à tonalidade declarada;
* montar timeline harmônica inicial por seção;
* registrar diagnósticos harmônicos iniciais;
* agregar resumo harmônico da música;
* aplicar configuração inicial de harmonizer;
* gerar vozes MIDI iniciais;
* montar payload final para exportadores;
* retornar `EngineResult`.

Modelos atuais:

* `EngineResult`
* `EngineExportPayload`
* `EngineSong`
* `EngineHarmonySummary`
* `EngineSection`
* `EngineMidiEvent`
* `EngineEvent`
* `EngineChord`
* `EngineLyric`
* `SectionHarmonyAnalysis`
* `HarmonicTimelineEvent`
* `HarmonyVoiceNote`
* `HarmonyDiagnostic`
* `HarmonizerConfig`
* `TonalCenter`
* `ChordSymbol`

Regra:

* a Engine não conhece objetos do parser.
* `EngineChord` mantém o símbolo original e o símbolo analisado.
* `SectionHarmonyAnalysis` usa somente eventos e acordes da Engine.
* quando `metadata.key` existe, a análise calcula intervalos relativos e graus harmônicos iniciais.
* tonalidade inválida deve ser reportada como diagnóstico, sem interromper a Engine.
* seções sem acordes e graus inesperados devem ser sinalizados por diagnósticos.
* `HarmonizerConfig` controla número de vozes, canal MIDI, oitava base e velocity.
* `EngineExportPayload` é o contrato consumido pelos exportadores.

---

# 11. Alinhamento

Funcionalidade prevista.

Objetivos:

* identificar palavras;
* identificar frases;
* alinhar letra e áudio;
* gerar timestamps.

Tecnologia prevista:

* WhisperX.

---

# 12. Geração MIDI

Implementado inicialmente na Engine.

Eventos atuais:

* Note On;

Eventos previstos:

* Note Off;
* Program Change;
* Control Change.

O sistema deverá permitir suporte a diferentes harmonizers.

---

# 13. Exportadores

Implementado:

* Debug JSON.

Primeira implementação real prevista:

* StageTraxx 4.

Exportações futuras:

* MIDI File;
* JSON;
* XML;

---

# 14. Interface

Implementado:

* janela principal;
* Drag & Drop;
* seleção de arquivos;
* detecção automática;
* botão GERAR.

Previsto:

* resumo da música;
* barra de progresso;
* log visual;
* configurações;
* preferências.

---

# 15. Tratamento de Erros

O sistema deverá informar claramente:

* ausência de áudio;
* ausência de cifra;
* arquivo inválido;
* formato desconhecido;
* erro de leitura;
* erro de processamento;
* erro de exportação.

---

# 16. Requisitos Não Funcionais

* arquitetura em camadas;
* baixo acoplamento;
* código modular;
* tipagem forte;
* testes automatizados;
* documentação atualizada;
* interface funcional;
* evolução incremental.

---

# 17. Estado Atual

Implementado:

* arquitetura em camadas;
* GUI funcional;
* detecção automática de arquivos;
* parser estruturado;
* payloads tipados;
* builders completos;
* eventos de domínio;
* modelos da Engine;
* Engine desacoplada do parser;
* análise harmônica;
* timeline harmônica;
* diagnósticos;
* configuração de harmonizer;
* voice leading inicial;
* payload de exportação;
* exportador debug JSON;
* testes automatizados.

Validação atual:

```text
pytest: 162 passed
GUI smoke: OK
```

Próxima fase:

* exportador StageTraxx inicial;
* refinamento de eventos MIDI;
* formatos de saída finais.
