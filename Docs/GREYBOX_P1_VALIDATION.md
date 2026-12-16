# Greybox P1 — validação de terreno, navegação e colisões

**Estado:** BLOQUEADO / validação ainda não executada no Unreal Editor.  
**Gate:** P2 não pode começar até todos os critérios obrigatórios deste documento passarem.  
**Escopo:** Oakhaven em Maré Baixa, Maré Alta e nas transições entre fases.

> Este documento é um protocolo de QA. A existência do subsistema C++ de maré não comprova que exista Landscape, NavMesh, colisores ou rotas jogáveis. Não marcar nenhum teste como aprovado sem evidência de execução no projeto Unreal.

## 1. Inventário técnico atual

- [x] Enum de fase de maré (Low / High) no código.
- [x] `UEDMTideSubsystem` mantém a fase atual e publica mudança.
- [x] `UEDMLunarEventSubsystem` distribui o evento de mudança de fase.
- [ ] Mapa Greybox de Oakhaven versionado no projeto.
- [ ] Landscape/terreno e volumes de água configurados.
- [ ] Rotas e bloqueios dependentes da maré implementados.
- [ ] NavMesh cobrindo as duas configurações.
- [ ] Colisões físicas sincronizadas com a topologia visível.
- [ ] Testes automatizados ou sessão de QA com evidências.

## 2. Matriz obrigatória por estado

Executar cada linha em Maré Baixa e repetir em Maré Alta. Registrar resultado, mapa/build, plataforma, data e evidência (vídeo, screenshot ou log).

| Área | Verificação | Critério de aprovação |
|---|---|---|
| Terreno | Continuidade do chão, bordas, penhascos, cavernas e passagens | Sem buracos, faces invertidas, gaps ou superfícies atravessáveis indevidamente |
| Rotas | Espinha dorsal em terreno alto, costa baixa, canais e acessos às cavernas | Todas as rotas previstas para a fase são alcançáveis; rotas submersas ficam claramente indisponíveis |
| Colisão estática | Landscape, rochas, ruínas, paredes e limites | Colisor coincide com a geometria visível; personagem não atravessa nem flutua |
| Colisão dinâmica | Portas, pontes, bloqueios, plataformas e elementos ativados pela maré | Estado físico muda junto com o estado de gameplay e apresentação |
| Navegação | NavMesh e caminhos entre pontos de interesse | Caminhos válidos apenas por superfícies transitáveis; nenhum caminho atravessa água profunda ou obstáculo sólido |
| Agente | Caminhar, correr, saltar e parar em bordas | Sem queda inesperada, aprisionamento, jitter ou passagem por frestas |
| Interação | Âncoras de Memória e entradas/saídas de cavernas | Interações continuam acessíveis e não ficam dentro de colisores |
| Recuperação | Morte, respawn e retorno após mudança de maré | Spawn sempre em piso válido e sem softlock |

## 3. Testes de transição Low ⇄ High

1. Iniciar em Maré Baixa, percorrer todas as rotas marcadas e registrar pontos de referência.
2. Acionar Maré Alta durante deslocamento, em repouso e próximo de cada bloqueio dependente da maré.
3. Repetir o percurso em Maré Alta.
4. Reverter para Maré Baixa e repetir os mesmos pontos.
5. Repetir a transição com o personagem sobre ou junto de cada peça que muda de estado.

**Aprovação:** sem teleportes involuntários, queda através do terreno, personagem preso dentro de geometria, colisão antiga persistente, rota visualmente aberta mas fisicamente fechada, ou NavMesh desatualizada. Se uma superfície desaparecer/submergir sob o personagem, deve existir regra explícita e testada de reposicionamento seguro; não aceitar correção silenciosa por teleporte arbitrário.

## 4. Verificação de navegação

- Confirmar bounds e cobertura da NavMesh em ambas as fases.
- Recalcular/atualizar a navegação quando uma passagem muda de estado.
- Testar caminhos entre: costa, espinha dorsal alta, canais de maré, cavernas e Âncoras de Memória.
- Confirmar que agentes não planejam rotas através de água não navegável, rochas, paredes ou portas fechadas.
- Testar ida e volta; um destino alcançável não basta se o retorno ficar bloqueado.
- Verificar atualização em runtime e após reload do mapa.

## 5. Verificação de colisões

- Comparar visualização de colisão do Unreal com a malha visível.
- Conferir colisões de Landscape, Static Meshes, volumes de água e peças móveis.
- Verificar canais de colisão e respostas do Pawn/Character, câmera, interação e traces.
- Conferir sobreposição entre volumes de água e áreas navegáveis.
- Testar bordas, degraus, rampas, passagens estreitas e junções entre módulos.
- Confirmar que colisores desativados em uma fase não continuam bloqueando o jogador na outra.

## 6. Critérios de bloqueio do P2

P2 permanece bloqueado enquanto existir qualquer:
- queda pelo terreno ou colisão ausente/desalinhada;
- rota principal inacessível em uma fase sem sinalização/regra de design;
- caminho de navegação atravessando obstáculo ou área submersa não navegável;
- softlock causado por mudança de maré;
- divergência entre malha visível, colisão, navegação e estado de gameplay;
- teste sem evidência suficiente para confirmar o resultado.

## 7. Registro de execução

| Build/commit | Fase | Teste | Resultado | Evidência | Responsável/data |
|---|---|---|---|---|---|
| Pendente | Maré Baixa | Terreno / rotas / colisão / navegação | NÃO EXECUTADO | — | — |
| Pendente | Maré Alta | Terreno / rotas / colisão / navegação | NÃO EXECUTADO | — | — |
| Pendente | Low → High | Transição e sincronização | NÃO EXECUTADO | — | — |
| Pendente | High → Low | Transição e sincronização | NÃO EXECUTADO | — | — |
| Pendente | Ambas | Respawn / reload / retorno | NÃO EXECUTADO | — | — |

## 8. Próximos passos técnicos

1. Versionar o mapa Greybox P1 e identificar pontos de interesse/rotas por fase.
2. Implementar os estados de travessia em componentes/volumes modulares; evitar deformar todo o Landscape a cada ciclo.
3. Ligar a mudança de maré à colisão e à atualização de navegação como uma única transação de gameplay.
4. Criar testes de automação para as regras de transição e uma checklist de QA manual para traversal.
5. Executar no Unreal Editor, corrigir falhas e anexar evidências.
6. Só então atualizar este gate para APROVADO e iniciar P2.

**Nota de validação:** não há evidência de compilação ou execução do mapa neste momento. A aprovação depende de execução real no Unreal Engine; leitura do código-fonte, isoladamente, não satisfaz o gate.
