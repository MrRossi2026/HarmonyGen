## HG-0001

### Decisão

Cada música ficará em sua própria pasta dentro de `examples/`.

Os arquivos originais manterão seus nomes.

O HarmonyGen nunca sobrescreverá os arquivos de entrada.

Todos os arquivos gerados utilizarão o nome da música como prefixo.

## HG-0003

### Objetivo

Criar o modelo interno `Song`, que será utilizado por todos os importadores do HarmonyGen.

### Concluído

- Classe `Metadata`
- Classe `Song`
- Primeiro teste automatizado
- Ambiente preparado para testes com `pytest`

### Próximo

Implementar a `ImporterFactory`.
