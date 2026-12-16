# Greybox de Oakhaven — preparação do mapa e NavMesh

**Alvo:** Unreal Engine 5.4  
**Mapa:** `/Game/Maps/L_Oakhaven_Greybox`  
**Gerador:** `Content/Python/BuildOakhavenGreybox.py`  
**Status:** gerador versionado; mapa ainda precisa ser gerado e validado no Unreal Editor.

## Escopo desta etapa

Somente:
- bloco de terreno e marcos de Oakhaven;
- superfícies com colisão para traversal;
- volume de cobertura da NavMesh;
- preparação da cena para comparar as fases de maré.

Não implementar nesta etapa combate, personagens finais, gacha, UI, rede ou progressão.

## Gerar o mapa no Editor

1. Abra `EcoDasMares.uproject` com Unreal Engine 5.4.
2. Aguarde a compilação dos módulos e confirme que o projeto abre sem erros.
3. Confirme que os plugins **Python Script Plugin** e **Editor Scripting Utilities** estão habilitados. O projeto já os declara como enabled.
4. Abra o Python Console/Output Log no Editor.
5. Execute o script `Content/Python/BuildOakhavenGreybox.py` com o comando `py` e o caminho completo do arquivo.
6. Salve o mapa em `Content/Maps/L_Oakhaven_Greybox.umap` se o Editor não o salvar automaticamente no diretório esperado.
7. Não execute novamente o gerador se o mapa já existir: ele interrompe intencionalmente para evitar sobrescrever trabalho manual.

O script usa primitivas Cube do Engine para criar superfícies simples com perfil de colisão `BlockAll`, PlayerStart e um NavMeshBoundsVolume cobrindo a área. Os nomes e tags dos atores identificam espinha dorsal, costa, canal, caverna e plataformas de Âncora de Memória.

## Construção da NavMesh

1. Abra `L_Oakhaven_Greybox`.
2. Em **Project Settings → Navigation System**, confirme **Auto Create Navigation Data**.
3. Confirme que existe um ator `RecastNavMesh-Default` no mundo e que `P1_NavMeshBounds_Oakhaven` cobre o terreno jogável em altura e largura.
4. Selecione o NavMeshBoundsVolume e ajuste sua escala/posição se qualquer plataforma ficar fora do volume.
5. Use **Build → Build Paths** (ou o comando de build de navegação disponível na versão instalada).
6. Pressione **P** no viewport para visualizar a NavMesh.
7. Verifique que a NavMesh cobre as superfícies transitáveis e não atravessa os vazios dos canais, bordas ou paredes da caverna.
8. Salve o mapa e registre screenshot com a NavMesh visível.

### Configuração de runtime para testes de maré

Para testar bloqueios que mudam durante o jogo, configure o RecastNavMesh para **Dynamic** em Runtime Generation no Details/Project Settings, caso os componentes de bloqueio sejam movidos/ativados em runtime. Se o primeiro teste for apenas uma fotografia estática de cada fase, pode-se reconstruir a navegação entre as execuções. Não misturar resultados de uma NavMesh estática com uma transição dinâmica sem registrar essa diferença.

## Layout inicial (blockout)

- **Espinha dorsal central e crista norte/leste:** piso alto, deve permanecer seguro nas duas marés.
- **Prateleiras costeiras oeste/leste/sul:** superfícies baixas para testes de acessibilidade na Maré Baixa.
- **Canal de maré:** vazio deliberado entre margens; não deve receber polígonos navegáveis sobre água profunda.
- **Aproximação e câmara da caverna:** superfícies separadas para testar entrada, retorno e colisão em corredores.
- **Pads de Âncora de Memória:** superfícies estáveis para futura validação de interação e pontos de referência.

As peças são primitivas de blockout, não o terreno artístico final nem um Landscape esculpido. A topografia pode ser refinada após o teste de escala e conectividade.

## Limites conhecidos — não marcar como concluído

- O script ainda não foi executado no Unreal Editor nesta sessão.
- O mapa binário `.umap` ainda não está confirmado no repositório.
- O NavMeshBoundsVolume foi adicionado pelo gerador, mas a cobertura real da NavMesh depende do build no Editor.
- Os rótulos/tags Low/Both são metadados de organização; ainda não implementam submersão, bloqueio ou alternância de rotas.
- Ainda não existem volumes de água, NavModifierVolumes ou lógica que atualize obstáculos/navmesh na troca de maré.
- A colisão BlockAll das primitivas precisa ser inspecionada no viewport e testada com um Character real.

## Evidência obrigatória para liberar o próximo passo

Anexar ao commit:
1. Screenshot do mapa em vista superior com atores e labels.
2. Screenshot com tecla **P** ligada, mostrando cobertura da NavMesh.
3. Screenshot do Details do NavMeshBoundsVolume com bounds cobrindo o mapa.
4. Vídeo curto do personagem caminhando pela espinha dorsal, costa e caverna.
5. Logs de build sem erros de navegação.

Somente depois disso criar o passe de volumes/obstáculos por fase e executar a matriz Low/High Tide do documento `GREYBOX_P1_VALIDATION.md`.
