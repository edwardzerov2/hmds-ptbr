# Harvest Moon DS — PT-BR

Era para ser a tradução de um jogo, mas aparentemente não sei começar um projeto sem aumentar o escopo dele.

A ideia inicial era traduzir *The Tale of Two Towns* para o português brasileiro. Como já estava mexendo na estrutura dos arquivos e desenvolvendo ferramentas para extrair os textos, aproveitei para preparar outros três jogos da franquia.

E cá estamos, com quatro jogos e mais de 74 mil entradas para lidar.

A ideia do projeto é tornar esses jogos mais acessíveis para quem quer conhecer a franquia ou simplesmente revisitar alguns dos clássicos do Nintendo DS.

Estou utilizando ferramentas próprias e o auxílio de IA para a tradução bruta, porque traduzir tudo isso na mão seria uma ótima maneira de perder a sanidade. A parte mais importante, no entanto, continua sendo a revisão, a adaptação dos diálogos e os testes dentro dos jogos.

## Como andam as coisas?

| Jogo | Tradução | Revisão | Status |
|---|---:|---:|---|
| [The Tale of Two Towns](two-towns/) | 100%¹ | — | Em revisão |
| [Grand Bazaar](grand-bazaar/) | 100%¹ | — | Aguardando testes |
| [Island of Happiness](island-of-happiness/) | 21,5% | — | Em tradução |
| [Sunshine Islands](sunshine-islands/) | 0% | — | Em preparação |
| **Total** | **55,9%** | **—** | **Em desenvolvimento** |

Os dois primeiros já chegaram ao fim da tradução bruta dos textos identificados, e Island of Happiness já começou a ganhar textos em português. Enquanto isso, ainda falta jogar, revisar e descobrir tudo o que precisa de um ajuste nos jogos anteriores.

¹ A porcentagem considera apenas as entradas identificadas como traduzíveis. Ainda há textos a investigar e recursos fora dos bancos de mensagens. A revisão é acompanhada separadamente e ainda não possui uma contagem percentual.

<details>
<summary><strong>Estatísticas dos catálogos</strong></summary>

| Jogo | Total | Traduzíveis | Traduzidas | Restantes | Ignoráveis | A investigar |
|---|---:|---:|---:|---:|---:|---:|
| Two Towns | 31.192 | 23.826 | 23.826 | 0 | 6.739 | 627 |
| Grand Bazaar | 10.944 | 7.606 | 7.606 | 0 | 3.182 | 156 |
| Island of Happiness | 13.083 | 11.962 | 2.569 | 9.393 | 1.112 | 9 |
| Sunshine Islands | 19.240 | 17.473 | 0 | 17.473 | 1.638 | 129 |
| **Total** | **74.459** | **60.867** | **34.001** | **26.866** | **12.671** | **921** |

- **Total:** todas as entradas nos bancos extraídos, incluindo repetições.
- **Traduzíveis:** entradas identificadas como textos destinados ao jogador e que precisam de tradução.
- **Traduzidas:** entradas traduzíveis com `pt_BR` preenchido.
- **Restantes:** entradas traduzíveis ainda sem tradução.
- **Ignoráveis:** registros vazios, dummy, nomes próprios, símbolos e mensagens internas que não precisam de tradução.
- **A investigar:** registros com códigos ou caracteres ainda não completamente decodificados.

A contagem é por ID, não por texto distinto. A classificação é preliminar e pode mudar depois dos testes e da investigação dos registros restantes.

</details>

### Acompanhamento individual

Para quem quiser acompanhar o desenvolvimento mais de perto, deixei o histórico, as informações técnicas e as tarefas de cada jogo nas seções abaixo.

<details>
<summary><strong>The Tale of Two Towns — Etapa 19 · Em revisão</strong></summary>

### Onde tudo começou

O jogo que deu início a essa brincadeira e que acabou servindo de base para boa parte das ferramentas utilizadas no projeto.

A tradução bruta dos textos em inglês identificados como destinados ao jogador já foi concluída. Agora começa a parte de revisar tudo e descobrir o que ainda precisa ser ajustado dentro do jogo.

### Catálogo

| Informação | Quantidade |
|---|---:|
| Total de entradas | 31.192 |
| Entradas não vazias | 31.136 |
| Textos distintos | 14.862 |
| Entradas preenchidas | 23.900 |
| Preenchimento do catálogo | 76,6% |

A diferença entre as entradas preenchidas e o total do catálogo não representa necessariamente textos que ainda precisam ser traduzidos.

### Histórico de desenvolvimento

**Preparação**

- Extração e decodificação dos bancos de mensagens.
- Identificação dos comandos internos e marcadores de texto.
- Verificação dos caracteres acentuados do português.
- Desenvolvimento das ferramentas de extração e reconstrução.
- Desenvolvimento do patcher em Python.

**Etapa 9 — 43,1% do catálogo**

- 13.429 entradas preenchidas.
- 1.754 novas traduções nesta etapa.
- Conclusão de 14 bancos de diálogos dos moradores de Konohana.
- Validação da estrutura do catálogo e preservação dos comandos internos.

**Etapa 19 — 76,6% do catálogo**

- 23.900 entradas preenchidas.
- Conclusão da tradução bruta dos textos identificados como destinados ao jogador.
- Diálogos dos moradores de Konohana e Bluebell.
- Eventos, itens, menus e tutoriais.
- Revisão da formatação e início dos testes no melonDS.

### Informações técnicas

Os principais bancos de mensagens trabalhados foram:

- `event_mes_data_us.bin`
- `mes_data_us.bin`

Durante o desenvolvimento, foram realizadas verificações de recodificação dos textos, identificação dos comandos internos e validação dos 31.192 IDs do catálogo.

Um dos problemas encontrados durante a validação foi causado por um espaço ausente após o marcador `<0x270E>`. Um detalhe pequeno, mas suficiente para gerar uma divergência na reconstrução dos dados.

Por isso, além dos próprios comandos, é importante preservar a estrutura ao redor deles.

**Restrições de formatação adotadas:**

- Máximo de 30 caracteres por linha.
- Até três linhas por bloco de diálogo.
- Preservação dos comandos e marcadores internos.

### O que falta?

- [x] Extrair os bancos de mensagens.
- [x] Verificar o suporte aos caracteres do português.
- [x] Desenvolver as ferramentas de reconstrução.
- [x] Concluir a tradução bruta dos textos identificados.
- [x] Validar a formatação do catálogo.
- [x] Iniciar os testes no melonDS.
- [ ] Revisar os diálogos dentro do jogo.
- [ ] Conferir a reconstrução final dos bancos.
- [ ] Investigar textos não decodificados.
- [ ] Traduzir elementos da interface fora dos bancos de mensagens.
- [x] Classificar inicialmente as entradas que não precisam de tradução.
- [ ] Revisar a classificação e investigar os registros pendentes.
- [ ] Preparar uma versão estável.

### Como testar

Este é o primeiro jogo com uma versão disponível para testes.

É necessário ter o Python 3.10 ou superior e um dump da versão americana do jogo (BKUE).

```sh
python3 patcher.py --rom "Harvest Moon DS - The Tale of Two Towns (USA).nds" --output "Two Towns PT-BR.nds"
```

**SHA-256 do dump utilizado:**

```text
60bd4757dd8932af5cb4ac84f8c0b805c1bdf839697d08cc5830956a23c0effb
```

Os testes estão sendo realizados no melonDS. Outros emuladores ainda não foram validados.

</details>

<details>
<summary><strong>Grand Bazaar — Etapa 3 · Aguardando testes</strong></summary>

### Aproveitando o trabalho anterior

Grand Bazaar compartilha parte da estrutura utilizada em Two Towns, o que permitiu reaproveitar algumas das ferramentas e do conhecimento adquirido durante o desenvolvimento do primeiro jogo.

Pelo menos dessa vez não precisei começar tudo do zero.

### Catálogo

| Informação | Quantidade |
|---|---:|
| Total de entradas | 10.944 |
| Entradas não vazias | 10.739 |
| Textos distintos | 8.203 |
| Entradas preenchidas | 7.624 |
| Preenchimento do catálogo | 69,7% |
| Entradas traduzíveis | 7.606 |
| Entradas traduzíveis preenchidas | 7.606 |
| Progresso da tradução bruta | 100%¹ |

### Histórico de desenvolvimento

**Preparação**

- Extração dos bancos de mensagens.
- Organização dos catálogos por ID.
- Adaptação das ferramentas utilizadas em Two Towns.
- Verificação das restrições de formatação.

**Etapa 1 — 20,1% do catálogo**

- 2.195 entradas preenchidas.
- Nomes e descrições de itens.
- Receitas, calendário e festivais.
- Menus e textos gerais.
- Validação dos comandos internos.
- Reconstrução sintética dos bancos.

**Etapa 2 — 61,9% do catálogo**

- 4.579 novas traduções.
- Diálogos dos moradores e eventos de amizade.
- Eventos de casamento e família.
- Tutoriais, lojas e clientes do bazar.
- Descrições dos itens e fichas dos moradores.

A meta de 60% foi atingida.

**Etapa 3 — Fim da tradução bruta**

- 850 novas entradas traduzidas.
- Diálogos restantes dos moradores, tutoriais e eventos.
- Festivais, casamentos e créditos.
- Validação dos comandos internos e do limite de 30 caracteres visíveis por linha.
- Classificação dos registros vazios, dummy, internos e não decodificados.

Agora falta testar a tradução no jogo e revisar os textos com calma. Os 100% representam os textos traduzíveis identificados, não uma versão final pronta para jogar.

### Informações técnicas

Por enquanto, estou mantendo as mesmas restrições de formatação utilizadas em Two Towns:

- Máximo de 30 caracteres por linha.
- Até três linhas por bloco de diálogo.
- Preservação dos comandos e marcadores internos.

Nas etapas 2 e 3, a reconstrução sintética dos dois bancos de mensagens foi concluída sem erros. Na etapa 3, os 10.944 IDs foram conferidos novamente; todos os marcadores dos textos traduzidos foram preservados.

Até agora, tudo funcionando como deveria nos testes estruturais. Falta descobrir se o jogo concorda comigo.

### O que falta?

- [x] Extrair os bancos de mensagens.
- [x] Adaptar as ferramentas de reconstrução.
- [x] Atingir 20% do catálogo.
- [x] Atingir 60% do catálogo.
- [x] Validar a reconstrução sintética dos bancos.
- [x] Concluir a tradução bruta dos textos identificados.
- [ ] Testar a tradução no melonDS.
- [ ] Revisar os diálogos e a formatação.
- [x] Classificar inicialmente as entradas que não precisam de tradução.
- [ ] Investigar os 156 registros não decodificados.
- [ ] Disponibilizar uma versão para testes.
- [ ] Preparar uma versão estável.

</details>

<details>
<summary><strong>Island of Happiness — Etapa 1 · Em tradução</strong></summary>

### Um pouco diferente dos anteriores

Island of Happiness utiliza uma estrutura diferente da encontrada em Two Towns e Grand Bazaar, mas compartilha características com Sunshine Islands.

A ideia é desenvolver uma base de ferramentas que possa ser utilizada nos dois jogos, evitando fazer o mesmo trabalho duas vezes.

### Catálogo

| Informação | Quantidade |
|---|---:|
| Total de entradas | 13.083 |
| Entradas não vazias | 13.052 |
| Textos distintos | 11.933 |
| Entradas preenchidas | 2.569 |
| Preenchimento do catálogo | 19,6% |
| Entradas traduzíveis | 11.962 |
| Progresso da tradução bruta | 21,5% |

### Histórico de desenvolvimento

**Etapa 1 — 21,5% dos textos traduzíveis**

- 2.569 entradas traduzidas.
- Textos iniciais, manejo dos animais e mensagens da fazenda.
- Calendário, festivais, menus, escolhas de diálogo e rankings.
- Itens, descrições, melhorias e fichas dos moradores.
- Diálogos dos visitantes e moradores secundários.
- Créditos e mensagens de conexão.

Também revisei a classificação do catálogo: mais 244 registros são nomes ou textos que devem permanecer como estão, e mais um precisa de investigação. Eles não entram no progresso da tradução.

### Informações técnicas

- Extração inicial dos textos concluída.
- Utilização de compressão LZ11.
- Utilização de tabelas de caracteres personalizadas.
- Possibilidade de compartilhar ferramentas com Sunshine Islands.

A análise dos textos originais e de uma captura do jogo confirmou o mesmo padrão adotado nos Harvest Moon anteriores: 30 caracteres visíveis por linha e três linhas por caixa de diálogo comum.

Nesta etapa, validei o limite de linha dos novos textos, a preservação dos comandos internos (como `@w` e `@p`) e as quebras de linha `@n`. Para as variáveis de nome, foi utilizada uma reserva estimada de oito caracteres. Fichas, menus e outros textos com layout próprio seguem a estrutura original.

A reconstrução dos bancos e a exibição dos acentos ainda precisam de testes com a ROM; o catálogo não é uma versão jogável neste momento.

### O que falta?

- [x] Extrair os textos.
- [x] Organizar o catálogo.
- [ ] Validar as restrições de formatação.
- [ ] Validar as ferramentas de reconstrução.
- [x] Iniciar a tradução bruta.
- [ ] Concluir a tradução.
- [ ] Testar no melonDS.
- [ ] Revisar os textos.
- [x] Classificar inicialmente as entradas que não precisam de tradução.
- [ ] Revisar a classificação e investigar os registros pendentes.
- [ ] Disponibilizar uma versão para testes.
- [ ] Preparar uma versão estável.

</details>

<details>
<summary><strong>Sunshine Islands — Em preparação</strong></summary>

### Mais uma ilha para a coleção

Assim como Island of Happiness, Sunshine Islands já teve seus textos extraídos e está aguardando o início da tradução.

Boa parte do trabalho técnico realizado em Island of Happiness poderá ser aproveitada aqui.

### Catálogo

| Informação | Quantidade |
|---|---:|
| Total de entradas | 19.240 |
| Entradas não vazias | 19.160 |
| Textos distintos | 16.298 |
| Entradas preenchidas | 0 |
| Preenchimento do catálogo | 0% |

### Informações técnicas

- Extração inicial dos textos concluída.
- Utilização de compressão LZ11.
- Utilização de tabelas de caracteres personalizadas.
- Estrutura semelhante à de Island of Happiness.

As restrições de formatação serão verificadas individualmente antes do início da tradução.

### O que falta?

- [x] Extrair os textos.
- [x] Organizar o catálogo.
- [ ] Validar as restrições de formatação.
- [ ] Adaptar as ferramentas de reconstrução.
- [ ] Iniciar a tradução bruta.
- [ ] Concluir a tradução.
- [ ] Testar no melonDS.
- [ ] Revisar os textos.
- [ ] Classificar as entradas que não precisam de tradução.
- [ ] Disponibilizar uma versão para testes.
- [ ] Preparar uma versão estável.

</details>

## Por trás da tradução

Além da tradução em si, boa parte do projeto envolve entender como os jogos armazenam seus textos e como modificá-los sem quebrar alguma coisa no processo.

Felizmente, os quatro jogos já possuem os caracteres acentuados do português nas fontes originais. Pelo menos uma dor de cabeça a menos.

Os jogos foram organizados em dois grupos de acordo com suas semelhanças técnicas:

- The Tale of Two Towns e Grand Bazaar.
- Island of Happiness e Sunshine Islands.

Isso permite reaproveitar ferramentas e soluções entre os jogos de cada grupo.

<details>
<summary><strong>Ferramentas e processo de tradução</strong></summary>

O processo consiste em:

1. Extrair e decodificar os bancos de mensagens.
2. Organizar os textos em catálogos identificados por ID.
3. Realizar a tradução bruta.
4. Validar os caracteres, comandos internos e formatação.
5. Reconstruir os bancos de mensagens.
6. Aplicar as alterações na ROM.
7. Testar dentro do jogo.
8. Revisar, corrigir e repetir.

Os catálogos utilizam o campo `pt_BR` para armazenar as traduções.

O preenchimento desse campo não significa necessariamente que uma entrada já foi revisada ou validada dentro do jogo.

</details>

<details>
<summary><strong>Sobre o patcher</strong></summary>

O patcher foi desenvolvido em Python para automatizar a aplicação das traduções.

Entre suas funcionalidades estão:

- Verificação da ROM original por SHA-256.
- Validação dos caracteres antes da aplicação.
- Reconstrução dos bancos de mensagens.
- Realocação dos dados quando necessário.
- Atualização de CRC.
- Diagnóstico de divergências durante a reconstrução.
- Geração de relatórios de erros.

Os relatórios de diagnóstico incluem:

- `patcher-encoding-errors.json`
- `patcher-errors.json`

A ideia é manter a aplicação da tradução o mais simples possível para quem só quer jogar, deixando a parte complicada por conta das ferramentas.

</details>

## Quero jogar, como faço?

Por enquanto, apenas *The Tale of Two Towns* está disponível para testes pelo patcher deste repositório. Grand Bazaar já tem a tradução bruta do catálogo, mas ainda precisa de validação em uma ROM e de suporte no patcher distribuído.

As instruções de instalação, os requisitos e as informações sobre a versão da ROM estão na seção correspondente ao jogo.

Conforme as outras traduções forem avançando, suas respectivas instruções também serão disponibilizadas.

## Sobre a qualidade das traduções

Uma tradução bruta concluída não significa uma tradução pronta.

Ainda podem existir frases estranhas, textos cortados, termos inconsistentes e elementos que continuam em inglês.

Não quero simplesmente preencher um catálogo, colocar um 100% no README e chamar isso de tradução concluída.

Quero preservar a personalidade dos personagens, o humor dos diálogos e a identidade de cada jogo. A ideia é que você consiga jogar sem ficar pensando que está jogando uma tradução.

Isso provavelmente vai levar mais tempo do que a própria tradução bruta, e tudo bem.

## Encontrou alguma coisa estranha?

Pode abrir uma issue.

Se encontrar algum diálogo estranho, texto cortado, erro de português ou simplesmente achar que determinada frase poderia ficar melhor, mande uma captura de tela e explique onde encontrou o problema.

Não precisa saber programar ou entender como os arquivos funcionam para ajudar. Conhecer os jogos e seus personagens já é uma grande contribuição.

Para quem quiser mexer diretamente nas traduções, os catálogos estão disponíveis nas respectivas pastas.

## Aviso

Este é um projeto de fã para fã, sem qualquer vínculo com as desenvolvedoras ou distribuidoras dos jogos.

O repositório disponibiliza apenas os arquivos de tradução e a ferramenta necessária para aplicá-los. Nenhuma ROM completa será distribuída.

Todos os direitos pertencem aos seus respectivos proprietários.

---

No fim das contas, é um projeto que estou fazendo porque gosto desses jogos, gosto de mexer com essas coisas e aparentemente tenho dificuldade em manter meus projetos pequenos.

Espero que se divirtam jogando tanto quanto estou me divertindo fazendo isso.
