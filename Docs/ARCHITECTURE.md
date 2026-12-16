# Arquitetura técnica — Eco das Marés

**Status:** fundação inicial; ainda não compilada na Unreal.  
**Engine-alvo:** Unreal Engine 5.4+.  
**Fonte normativa:** Prompt Mestre fornecido pelo usuário.

## Princípios
1. Separar estado/simulação de gameplay da representação visual.
2. Usar Mass Entity para populações e processamento orientado a dados; manter Actor/UObject para composição, interação e integração com Unreal.
3. Eventos de domínio sincronizam maré, névoa, áudio e buffs. A apresentação consome eventos, mas não define estado autoritativo.
4. História solo suporta simulação local; Raides usam autoridade de servidor.
5. Gacha, Astritas, Waveplates, pity, drops e recompensas online devem ser validados no servidor.
6. Regras e balanceamento devem ser data-driven, não números normativos dispersos pelo código.

## Camadas
- Core: GameInstance, contratos e configuração.
- Simulation: maré, Lucidez, Dúvida, combate e progressão.
- ECS: entidades, fragments, processors e traits Mass.
- Presentation: Actors, Niagara, áudio, câmera e UI.
- Networking: adaptadores local e servidor autoritativo.
- Online Services: identidade, persistência, matchmaking, guildas, temporadas e economia. Backend ainda não escolhido.

## Barramento de Eventos Lunar
A simulação publica eventos tipados. Maré e durações devem ser configuráveis até que o documento completo forneça valores explícitos. Áudio, VFX, buffs e topologia reagem aos eventos sem se tornarem fonte de verdade.

## Gates de qualidade
- Compilação Development Editor.
- Testes automatizados de regras puras.
- Integração: transições de maré, névoa e Lucidez.
- Rede: autoridade, reconexão e prevenção de recompensas duplicadas.
- Profiling no hardware-alvo antes de declarar 60 FPS.

## Pendências
- Documento completo com elenco nominal, raridades, classes e sete reações.
- Curvas/durações numéricas de maré, névoa, Lucidez e Dúvida.
- Backend autorizado e política de hospedagem.
- Escolha Perforce ou Git LFS com locking.
- Plataformas e hardware-alvo para orçamento de desempenho.
