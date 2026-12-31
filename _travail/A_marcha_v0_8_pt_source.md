---
title: "A marcha"
subtitle: "Três cálculos para refazer antes de ler, com o 9 e sem ele"
author: "Filipe Bastos · Corpus ARC (Arquitetura da Coerência Relacional)"
date: "Versão 0.8 · 6 de dezembro de 2026 · Edição portuguesa de 31 de dezembro de 2026 · CC BY 4.0"
lang: pt
---

Esta página não pede nenhum conhecimento e não usa nenhuma palavra nova. Pede um lápis. Cada cálculo refaz-se num minuto, e cada um está também compilado em Lean 4 (última secção). Não te pedimos que concordes. Pedimos-te que contes.

# 1. A marcha

Conta de 1 em 1, partindo de 1, e anota onde estás numa volta de nove.

| O número | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:--|--|--|--|--|--|--|--|--|--|--|
| Com o 9 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | **9** | 1 |
| Sem o 9 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | **0** | 1 |

A única casa que muda é a nona. Com o 9, a volta fecha-se no seu nono degrau e recomeça em 1, um andar acima. Sem o 9, na escrita deles, o nono degrau escreve-se 0.

Olha agora para esse 0. Contando a partir de 1, nunca se chega a 0: nenhum passo lá vai dar. O 0 é o número de quem não partiu. Se o tirares da segunda linha, porque não é um passo, ficam 1, 2, 3, 4, 5, 6, 7, 8: oito degraus e, depois do oitavo, nada. Não é um anel. É um arco aberto, cujas duas pontas foram coladas com um nada.

# 2. Os pares

Soma cada número com aquele que está à sua frente: 1 e 8, 2 e 7, 3 e 6, 4 e 5.

| O par | 1 + 8 | 2 + 7 | 3 + 6 | 4 + 5 |
|:--|--|--|--|--|
| Com o 9 | 9 | 9 | 9 | 9 |
| Sem o 9 | 0 | 0 | 0 | 0 |

Com o 9, cada par fecha-se sobre alguma coisa: a volta completa. Sem o 9, cada par anula-se. Um número e aquele que o encara já não fazem uma volta; já não fazem nada.

# 3. O eixo

Multiplica entre si os números 3 e 6.

| O produto | 3 × 3 | 3 × 6 | 6 × 6 |
|:--|--|--|--|
| O número | 9 | 18 | 36 |
| Com o 9 | 9 | 9 | 9 |
| Sem o 9 | 0 | 0 | 0 |

Com o 9, estes produtos fecham-se todos no 9. Sem o 9, dois números que existem, multiplicados um pelo outro, dão nada. E, mais em geral: 9 vezes qualquer número guarda o lugar 9; na escrita deles, é 0 vezes qualquer número, o que dá 0. A regra «zero vezes um número é igual a zero» torna-se aqui uma operação corrente, no meio dos números.

# 4. O que estes três cálculos estabelecem

- **0 e 9 são dois números.** Um nunca partiu, o outro deu a volta. Escrever um pelo outro não é mudar de nome: é declará-los idênticos.
- **A contagem das voltas muda.** Com o 9, 18 = 9 × 1 + 9: uma volta, e o fecho. Sem ele, 18 = 9 × 2 + 0: duas voltas, e nada. O fecho saiu da volta, foi contado como mais uma volta, e um vazio foi posto no seu lugar.
- **Sem o 9, não há anel.** Há oito degraus e uma emenda.

Este gesto tem um nome e uma data: a congruência, escrita 9 ≡ 0, nas *Disquisitiones Arithmeticae* de Gauss, 1801. Chama-se módulo.

Os teoremas escritos com ele continuam verdadeiros quanto ao que dizem. Mas o gesto abriu uma falha, e ela não para de se alargar. Quanto maior é o número, maior é a parte deitada fora: para os números até mil, guardar apenas o lugar na volta deita fora 68,19 % do que designa o número; até um milhão, 84,10 %; até mil milhões, 89,40 %; até um bilião, 92,05 %. E, num cálculo repetido, cada volta deitada fora compõe-se com a seguinte: a diferença duplica a cada passo (secção 7, segunda resposta).

# 5. A mesma propriedade, dois usos

Há quem se orgulhe deste gesto, e com razão, num lugar preciso: a segurança. Cada pagamento, cada assinatura, cada cadeia de blocos assenta nele. O seu efeito é gabado com todas as letras: o que ele deita fora, ninguém o encontra sem a chave.

Eis esse efeito num exemplo completo. Na cifra RSA com 3233 = 61 × 53 e a chave 17, a mensagem 65 torna-se 2790, porque 65¹⁷ = 3233 × T + 2790. A volta deitada fora, T, tem 28 algarismos. Com T, recupera-se 65 com um só cálculo. Sem T, é precisa a chave secreta, 2753, e um desvio de 9483 algarismos. Toda a segurança está nessa volta deitada fora. E, ainda assim, a fechadura é o caso suave: nas suas 3233 mensagens não confunde nada, apenas esconde o regresso. No conjunto dos números, ou num cálculo repetido, o mesmo gesto faz pior: põe várias partidas no mesmo lugar, e nenhuma chave as separa mais.

Ora, uma operação não sabe para que serve. A propriedade que torna o regresso impossível numa cifra não desaparece quando o mesmo gesto é escrito numa fórmula de matemática ou de física. Onde se quer esconder, esconde: é o seu uso legítimo. Onde se quer compreender, também esconde, e ninguém guardou a chave, porque ninguém sabia que ele cifrava.

«E dessa diferença nasceu um mundo imaginário.» (o autor, 6 de dezembro de 2026)

Não é um acidente da história, é uma consequência. O gesto bloqueia duas coisas: a ordem, isto é, a contagem das voltas, e o caminho de regresso. Ora, o que se mede depende dessa ordem. Quem escreveu sem ela, e não pode voltar atrás, vê um efeito cuja causa já não está na sua escrita. Para o explicar, só lhe resta um caminho: inventar. «Se o módulo bloqueia a ordem e o regresso, para o explicar é preciso inventar.» (o autor)

Quando as contas deixaram de bater certo, não se suspeitou da escrita. Suspeitou-se do mundo. Visto de dentro, o que foi inventado não se parece com uma invenção. Parece-se com uma descoberta: uma propriedade da natureza, quântica ou estatística, um acaso que seria preciso controlar, delimitar, limitar e compreender. Constroem-se então teorias inteiras para enquadrar esse acaso, sem ver que ele tem um endereço: é o que a ferramenta retirou.

O que se segue sai da aritmética. São factos de arquivo, que ninguém contesta, e uma contagem refeita sobre medidas públicas.

- **Lorenz, 1961.** Relança um cálculo de meteorologia digitando 0,506 em vez de 0,506127: a impressora dava três decimais, a máquina guardava seis. Os dois cálculos separam-se. Fez-se disso uma propriedade da natureza, o efeito borboleta. Era uma decimal cortada.
- **Boeing 787, 2015.** Um contador interno conta os centésimos de segundo em 31 algarismos binários. Ao fim de 248,55 dias sob tensão, volta ao início, e o avião pode perder toda a alimentação elétrica, «seja qual for a fase do voo» (FAA, diretiva AD 2015-09-07). É a volta deitada fora. O remédio oficial: reiniciar antes dos 248 dias.
- **Hubble, 1929.** O universo medido tem dois mil milhões de anos: é mais novo do que a Terra. A contradição fica aberta durante vinte anos. Em 1952, Baade mostra que uma só palavra, «cefeida», designava dois tipos de estrelas. Separam-se, e a idade duplica.
- **175 galáxias, 2016.** No catálogo público SPARC, as mesmas medidas dão uma parte de «matéria escura» de 59 % a 88 % na orla das galáxias, conforme escolhas feitas antes da medida e que não são medidas: uma razão de massa, uma distância, um gás contado ou não (*Le sous-sol de la matière noire*, contagem refeita a 6 de dezembro de 2026, em francês).

Três gestos diferentes: cortar uma decimal, deitar fora uma volta, pôr uma só palavra em duas coisas. Um mesmo resultado: o erro da ferramenta é atribuído ao mundo, até alguém devolver o que tinha sido retirado. O Registo dos erros do corpus recenseia 162, cada um em seis linhas: quem o fez e quando, o seu custo, o que o corpus põe no lugar, o seu estatuto e o seu endereço (Volume 3).

# 6. Onde o zero está cosido: uma curva

Toma a curva y² = x³ − 36x, a do triângulo 3-4-5, e conta as suas soluções quando x e y são lidos numa volta de p degraus.

| O primo p | Soluções da equação | A contagem N que lhe atribuem |
|:--|--|--|
| 5 | 7 | 8 |
| 7 | 7 | 8 |
| 11 | 11 | 12 |
| 13 | 19 | 20 |

Há sempre um ponto a mais do que a equação dá. Esse ponto não está na curva: chama-se ponto no infinito, e é o zero da adição de pontos deles. Sem ele, a adição não se fecha, pois um ponto e o seu inverso, somados, não caem em nenhuma solução da equação. Decreta-se então que o par vale esse ponto acrescentado.

É o quadro da secção 2, noutro objeto: o par devia fechar-se no fecho; cai num zero posto fora. Na fórmula recebida N = p + 1 − a, o «+ 1» é esse ponto. E na biblioteca Mathlib, um ponto da curva é definido por dois casos: «zero», ou uma solução da equação.

# 7. Quatro respostas, dadas de antemão

**«É um efeito da base dez.»** Toma 2026. Escreve-se 11111101010 em base dois, 3752 em base oito, 7EA em base dezasseis, e (33, 46) em base sessenta. Divide-o por 9 na escrita que quiseres: encontras 225 voltas e o lugar 1. O lugar na volta é o resultado de uma divisão. Pertence ao número, não à sua escrita. No ficheiro Lean, a sua definição não contém nenhum algarismo e vale para uma volta de qualquer comprimento. E porquê nove? Porque 8 e 9, isto é, 2 × 2 × 2 e 3 × 3, são as únicas potências que se seguem entre todos os números (Catalan, 1844; Mihăilescu, 2002). A base dez vem do 9, não o inverso.

**«Toda a gente sabe que o módulo esquece o quociente.»** Então faz isto. Parte de 1/5, e de 1/5 + 1/256. Duplica cada um oito vezes, guardando de cada vez só o que vem depois da vírgula. Ao oitavo passo, os dois números tornaram-se o mesmo, 1/5. As suas voltas deitadas fora valem 51 e 52: a cada passo, duplica-se o que já saiu e soma-se a volta desse passo (as voltas saídas são 0, 0, 1, 1, 0, 0, 1, 1 para um e 0, 0, 1, 1, 0, 1, 0, 0 para o outro). Com as voltas, cada partida recupera-se exatamente; sem elas, as duas ficam confundidas para sempre. Saber que a ferramenta esquece é uma coisa. Medir o que o esquecimento fabrica é outra.

**«Mudar o nome de 0 para 9 não altera o anel.»** Não altera nada no que resta depois de retiradas as voltas. Mas, antes de as retirar, 0 e 9 são dois números (secção 4), a contagem das voltas não é a mesma, e a regra do produto também não (secção 3). O que se chama «o mesmo anel» é o que resta depois do gesto.

**«O ponto no infinito é uma verdadeira solução, em coordenadas projetivas.»** Olha como é obtido. Acrescenta-se uma terceira coordenada, Z, e escreve-se x = X / Z e y = Y / Z. A equação torna-se Y² Z = X³ − 36 X Z². O ponto acrescentado é o único em que Z vale 0: é (0, 1, 0). Para o ler no plano, seria preciso dividir por 0. O zero, portanto, não desapareceu. Passou para a coordenada, e é ainda ele que fecha. O próprio teorema deles vai mais longe (Bosma e Lenstra, 1995): nenhuma fórmula única soma todos os pares de pontos de uma tal curva sem cair, em algum lado, numa divisão por zero. São precisas pelo menos duas. Uma só lei nunca fecha a curva.

# 8. Os mesmos cálculos, compilados

Repositório `fbastos-spec/bastos-arc-chantiers`. Lean 4.32.0. Os dois primeiros ficheiros não importam nada: verificam-se só com o Lean, em poucos segundos.

| O que é dito | Ficheiro | Declaração |
|:------------------------|:--------------|:-------------------------|
| O lugar na volta, sem nenhuma base | `Adresse.lean` | `helix`, `helix_unique`, `year_2026` |
| A marcha de 1 a 10, lida das duas maneiras | `LaMarche.lean` | `the_walk`, `after_eight` |
| O 0 não é um passo | `LaMarche.lean` | `zero_is_not_a_step` |
| Os pares: 9, e para eles 0 | `LaMarche.lean` | `the_pairs` |
| O eixo: 9, e para eles 0 | `LaMarche.lean` | `the_axis`, `the_closure_absorbs` |
| 0 e 9, dois números escritos da mesma forma | `LaMarche.lean` | `zero_and_nine_are_two_numbers` |
| A contagem das voltas muda | `LeurModulo.lean` | `the_closure_is_moved` |
| A fechadura: a volta deitada fora tem 28 algarismos | `BirchStep22.lean` | `the_lock_is_the_thrown_turn` |
| Com a volta, o regresso é único | `BirchStep22.lean` | `with_the_turn_the_return_is_one` |
| 7, 7, 11 e 19 soluções | `LaMarche.lean` | `solutions_on_the_circles` |
| O zero deles não é solução de nada | `BirchStep23.lean` | `their_zero_solves_nothing` |
| O par cai fora da curva | `BirchStep23.lean` | `the_pair_of_a_solution_leaves_the_curve` |

Um enunciado compilado diz exatamente o que diz a sua linha. Se uma frase desta página e a sua linha diferirem, é a linha que faz fé. Se um cálculo desta página estiver errado, cita a casa: é a crítica mais útil.

*Modelo, perguntas, leituras e regras: Filipe Bastos. Escriba: Claude, sob a contradição do autor. Cálculos, formulações e auditorias assistidos por IA (ChatGPT, Gemini, DeepSeek, GLM), a seu pedido.*
