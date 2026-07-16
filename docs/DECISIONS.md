# HarmonyGen - Architecture Decisions

> Registro das principais decisões arquiteturais do projeto.

---

# ADR-0001 - Python

## Decisão

O projeto é desenvolvido em Python.

## Motivos

* Ecossistema amplo para áudio e IA.
* Boa produtividade.
* Multiplataforma.
* Fácil manutenção.

---

# ADR-0002 - PySide6

## Decisão

A interface gráfica usa PySide6.

## Motivos

* Interface desktop moderna.
* Suporte a Drag & Drop.
* Multiplataforma.
* Boa base para distribuição futura.

---

# ADR-0003 - Separação entre GUI e Engine

## Decisão

A GUI não implementa regra de negócio.

Fluxo:

```text
GUI
    ↓
HarmonyEngine
```

A Engine centraliza o processamento.

## Motivos

* Testabilidade.
* Reutilização futura por CLI/API.
* Menor acoplamento.

---

# ADR-0004 - Parser baseado em SyntaxEvent

## Decisão

O parser produz `SyntaxEvent` com payloads tipados.

## Motivos

* Separar sintaxe de domínio.
* Facilitar suporte a múltiplos formatos.
* Manter o pipeline tipado.

---

# ADR-0005 - Parser independente do formato

## Decisão

O parser trabalha sobre uma representação comum de linhas e diretivas, não sobre um formato específico.

## Motivos

Facilitar suporte a:

* OnSong;
* ChordPro;
* TXT;
* formatos futuros.

---

# ADR-0006 - MetadataNormalizer único

## Decisão

Diretivas de metadados passam por um normalizador central.

## Motivos

* Centralizar aliases.
* Suportar variações de idioma.
* Evitar duplicação.

---

# ADR-0007 - ImportFactory

## Decisão

A escolha do importador é automática.

## Motivos

* Baixo acoplamento.
* Facilidade para adicionar formatos.

---

# ADR-0008 - Arquivos originais imutáveis

## Decisão

O HarmonyGen não modifica arquivos de entrada.

## Motivos

* Segurança.
* Reprodutibilidade.
* Evitar perda de dados.

---

# ADR-0009 - Desenvolvimento incremental

## Decisão

Cada sprint deve implementar uma fatia pequena, testada e funcional.

## Motivos

* Reduzir regressões.
* Facilitar depuração.
* Preservar GUI e testes funcionando.

---

# ADR-0010 - SongBuilder stateless

## Decisão

`SongBuilder` não mantém estado entre execuções.

## Motivos

* Previsibilidade.
* Testes simples.
* Menos risco de vazamento entre músicas.

---

# ADR-0011 - Builders baseados em handlers

## Decisão

`SongBuilder` delega tratamento de eventos para `EventHandlerRegistry`.

Componentes:

* `DirectiveEventHandler`
* `DefaultEventHandler`
* `DomainEventConverter`

## Motivos

* Reduzir acoplamento.
* Remover ramificações do builder.
* Facilitar novos payloads.

---

# ADR-0012 - Diretivas não são eventos musicais

## Decisão

Diretivas atualizam metadados ou seções, mas não entram em `Section.events`.

## Motivos

* `Section.events` deve conter apenas eventos musicais do domínio.
* A Engine não precisa filtrar diretivas.
* O modelo fica mais limpo.

---

# ADR-0013 - Engine possui modelos próprios

## Decisão

A Harmony Engine usa `EngineSong`, `EngineSection` e `EngineEvent`.

## Motivos

* Separar domínio persistente/intermediário da representação de processamento.
* Permitir evolução da Engine sem alterar `Song`/`Section`.
* Preparar análise harmônica real.

---

# ADR-0014 - Engine não conhece parser

## Decisão

A Engine não importa `SyntaxEvent`, `LineType` ou payloads do parser.

Fluxo correto:

```text
SyntaxEvent
    ↓
DomainEventConverter
    ↓
BaseEvent
    ↓
EngineEventConverter
    ↓
EngineEvent
```

## Motivos

* Desacoplamento completo entre parser e Engine.
* Testes mais claros.
* Evolução independente das camadas.

---

# ADR-0015 - Documentação por responsabilidade

## Decisão

A documentação permanece dividida por assunto:

* `ARCHITECTURE.md`
* `DECISIONS.md`
* `DOMAIN_MODEL.md`
* `PROJECT_LOG.md`
* `ROADMAP.md`
* `SPECIFICATIONS.md`

## Motivos

* Manutenção simples.
* Melhor rastreabilidade.
* Menos mistura entre histórico, arquitetura e planejamento.

---

# ADR-0016 - Contrato EngineExportPayload para exportadores

## Decisão

Exportadores devem consumir `EngineResult` e, principalmente, `EngineExportPayload`.

Fluxo:

```text
HarmonyEngine
    ↓
EngineExportPayload
    ↓
Exporters
```

## Motivos

* Evitar que exportadores reconstruam análise harmônica.
* Centralizar geração inicial de eventos MIDI na Engine.
* Permitir exportadores diferentes sobre o mesmo contrato.
* Manter StageTraxx, MIDI File, JSON e debug desacoplados da análise interna.
