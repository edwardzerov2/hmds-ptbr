# Harvest Moon DS — PT-BR

Um projeto de fã para fã, com o objetivo de trazer quatro jogos da franquia Harvest Moon para o português brasileiro.

Sempre gostei da ideia de completar o que falta nas traduções de jogos antigos e, dessa vez, resolvi me aventurar pelos Harvest Moon de Nintendo DS.

Comecei pelo *The Tale of Two Towns*, mas, já que estava mexendo com a extração dos textos, aproveitei para preparar os outros três jogos também.

A ideia é que, eventualmente, todos possam ser jogados em português, seja por quem está conhecendo a franquia agora ou por quem simplesmente quer revisitar esses jogos.

Estou utilizando ferramentas próprias e o auxílio de IA na tradução bruta dos textos, porque ninguém merece traduzir mais de 74 mil entradas na mão. Ainda assim, existe todo um trabalho de revisão, adaptação e testes dentro dos jogos.

## Como anda o projeto?

| Jogo | Entradas traduzidas | Progresso |
|---|---:|---:|
| [The Tale of Two Towns](two-towns/) | 11.675 / 31.192 | 37,4% |
| [Grand Bazaar](grand-bazaar/) | 0 / 10.944 | 0% |
| [Island of Happiness](island-of-happiness/) | 0 / 13.083 | 0% |
| [Sunshine Islands](sunshine-islands/) | 0 / 19.240 | 0% |
| **Total** | **11.675 / 74.459** | **15,7%** |

Esses números são referentes aos textos extraídos até agora. Ainda existem algumas coisas para investigar, principalmente textos presentes em imagens e elementos da interface.

Por enquanto, estou dando prioridade ao *The Tale of Two Towns*, começando pelos moradores de Konohana, descrições de itens e textos gerais do jogo.

Ainda tem bastante chão pela frente.

## O que pretendo fazer

- [x] Extrair os textos dos quatro jogos.
- [x] Fazer os jogos aceitarem os acentos do português.
- [x] Criar uma ferramenta para aplicar a tradução.
- [x] Começar os testes dentro do jogo.
- [ ] Completar The Tale of Two Towns.
- [ ] Completar Grand Bazaar.
- [ ] Completar Island of Happiness.
- [ ] Completar Sunshine Islands.
- [ ] Traduzir os elementos restantes da interface.
- [ ] Revisar tudo com calma.

## Quero jogar, como faço?

Por enquanto, apenas *The Tale of Two Towns* está disponível para testes.

Você vai precisar do Python 3.10 ou superior, de um dump da versão americana do jogo (BKUE).

Baixe os arquivos deste repositório e execute o seguinte comando na pasta do projeto:

```sh
python3 patcher.py --rom "Harvest Moon DS - The Tale of Two Towns (USA).nds" --output "Two Towns PT-BR.nds"
```

Depois é só abrir a ROM gerada no emulador e aproveitar.

A tradução está sendo testada no melonDS. Tudo que ainda não foi traduzido continuará aparecendo em inglês.

Caso queira conferir se está utilizando a mesma versão do jogo que utilizei nos testes, este é o SHA-256 do dump:

```
60bd4757dd8932af5cb4ac84f8c0b805c1bdf839697d08cc5830956a23c0effb
```

## Algumas considerações

Como a tradução ainda está longe de estar completa, provavelmente você vai encontrar algumas frases estranhas, textos cortados e coisas que continuam em inglês.

Felizmente, os quatro jogos já possuem os caracteres acentuados do português em suas fontes originais, o que acabou facilitando bastante essa parte do trabalho.

Não tenho a intenção de simplesmente preencher todos os textos e dar o projeto como concluído. Quero que a tradução seja natural e que dê gosto de jogar, respeitando a personalidade dos personagens e o estilo de cada jogo.

## Encontrou algum erro?

Pode abrir uma issue sem problema!

Se encontrar alguma frase estranha, descrição cortada ou até mesmo uma tradução que poderia ficar melhor, mande uma captura de tela e diga onde encontrou o problema.

Toda ajuda é bem-vinda, principalmente de quem já conhece os jogos e seus personagens.

Os arquivos de tradução também estão disponíveis nas respectivas pastas para quem quiser dar uma olhada ou contribuir.

## Aviso

Este é um projeto feito por fãs, sem vínculo com as desenvolvedoras ou distribuidoras dos jogos.

O repositório contém apenas os arquivos de tradução e a ferramenta para aplicá-los. Nenhuma ROM completa será disponibilizada.

Todos os direitos pertencem aos seus respectivos proprietários.

Espero que se divirtam jogando tanto quanto estou me divertindo fazendo isso.
