---
name: edicao-vertical
description: Receita técnica para montar vídeo vertical 1080x1920 para anúncio, com cortes, legenda queimada, área segura, volume e cartão final, usando ffmpeg. Use para editar as gravações do advogado a partir de um roteiro aprovado.
---

# Edição vertical

## Padrão

| Item | Valor |
| --- | --- |
| Tamanho | 1080x1920, 30 quadros por segundo, MP4 H.264 |
| Ritmo | Mudança de enquadramento a cada 2,5 s |
| Legenda | Português, no máximo 2 linhas, sempre acesa |
| Área segura | Nada de texto nos 250 px do topo e da base |
| Volume | -14 LUFS |
| Final | Cartão com o nome público e a inscrição na OAB. Em outra empresa, nome e contato, sem OAB |
| Trilha | Só com licença de uso. Sem trilha é melhor que trilha sem licença |

## Como gravar, para passar ao advogado

- Celular em pé, na altura dos olhos, de frente para uma janela.
- Um arquivo por fala. Espere um segundo em silêncio antes e depois.
- Errou, grave a fala de novo. Não precisa recomeçar o vídeo.
- Salve como `brutos/{ID}/1.mp4`, `2.mp4`, na ordem do roteiro.

## Montagem com o script

1. Escreva `brutos/{ID}/roteiro.json`:

```json
{
  "id": "R01",
  "falas": ["Primeira fala, igual ao roteiro.", "Segunda fala."],
  "cartao_final": ["Nome do escritório", "OAB/UF 00.000"]
}
```

2. Rode, trocando o caminho pelo da pasta desta skill:

```bash
python3 scripts/montar_video.py --brutos "brutos/R01" --saida "ciclos/AAAA-MM-DD/04-criativos/R01.mp4"
```

Opcional: `--trilha musica.mp3`, que entra baixa, por baixo da voz.

O script tira o silêncio do começo e do fim de cada fala, junta as falas, alterna o enquadramento, queima a legenda, acerta o volume e põe o cartão final. No fim, ele escreve duração, tamanho e volume. Confira esses números.

3. Tire três quadros e olhe: um no começo, um no meio e o cartão final.

```bash
ffmpeg -ss 1 -i R01.mp4 -frames:v 1 quadro.png
```

A legenda sai do roteiro. Se o advogado mudou uma palavra na gravação, corrija a fala no `roteiro.json` e rode de novo. Se a mudança for de sentido, o roteiro volta ao Compliance.

## Sem ffmpeg

Entregue um pacote para montar no Canva: a ordem dos arquivos, o texto da legenda de cada fala em até 2 linhas e o texto do cartão final. Com o conector do Canva ligado, crie o desenho em 1080x1920 e devolva o link. Sem o conector, o advogado monta com essa lista.

## Higgsfield

É opcional e cobra por crédito. Use para limpar áudio, trocar fundo ou criar imagem de apoio. Mostre o custo e espere o sim antes de gerar. Não troque rosto nem voz de ninguém sem autorização registrada, e nunca monte sobre vídeo de outra pessoa.
