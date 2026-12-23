<p align="center">
  <img src="imagens/capa.png" alt="A Lumi, robô da Touch Academy, ao lado de seis mesas com os agentes Espião, Copy, Compliance, Editor, Tráfego e Analista. Ela diz: o carimbo é sempre seu!" width="100%">
</p>

# Time de agentes de marketing

Um plugin para o Claude que organiza o marketing do seu escritório de advocacia, ou de outra empresa, em um ciclo por semana. O time pesquisa, escreve, revisa, edita e deixa a campanha montada. Você aprova cada etapa e publica.

É o material do curso **Time de agentes de marketing para escritórios**, da [Touch Academy](https://academy.touchworks.com.br).

### [⬇ Baixar o touch-agentes.zip](https://github.com/Touchworks-Consulting/touch-agentes/releases/latest/download/touch-agentes.zip)

Use este link, e não o botão verde **Code**. Ele traz sempre a versão mais nova, no formato que o Claude aceita.

## Como funciona

<img src="imagens/ciclo.png" alt="O ciclo da semana: você escreve a pauta, o Espião pesquisa, o Copy escreve e o Compliance revisa. Você aprova os roteiros. O Editor monta e você aprova os vídeos. O Tráfego planeja, você aprova a campanha e publica. O Analista faz o relatório." width="100%">

| Papel | O que faz | O que entrega |
| --- | --- | --- |
| **Diretor** | Coordena a semana e leva três decisões a você | A pauta e o andamento |
| **Espião** | Pesquisa anúncios públicos na Biblioteca de Anúncios da Meta | `01-dossie.md` |
| **Copy** | Escreve os roteiros, com a fonte de cada informação | `02-roteiros.md` |
| **Compliance OAB** | Confere cada roteiro com o Provimento 205/2021 | `03-parecer.md` |
| **Editor** | Corta, legenda e põe o cartão final nas suas gravações | vídeos em `04-criativos/` |
| **Gestor de Tráfego** | Planeja a campanha e deixa montada, sem publicar | `05-campanha.md` |
| **Analista** | Lê os números da semana e recomenda o próximo passo | `06-relatorio.md` |

## Como instalar

<img src="imagens/instalar.png" alt="Três passos: baixe o touch-agentes.zip sem descompactar, envie em Plugins no Claude e comece uma tarefa nova pela ficha do negócio." width="100%">

**No Claude Cowork**

1. Baixe o [touch-agentes.zip](https://github.com/Touchworks-Consulting/touch-agentes/releases/latest/download/touch-agentes.zip). Não descompacte.
2. Abra a [página de plugins do Claude](https://claude.ai/customize/plugins), escolha **Add**, depois **Upload plugin**, e selecione o arquivo.
3. Ligue os conectores que for usar: Meta Ads, Google Drive, Canva, Higgsfield e o seu CRM. O plugin não pede senha nem chave.
4. Comece uma tarefa nova, escolha a pasta do negócio e escreva `/touch-agentes:posicionamento-escritorio`. O Claude faz as perguntas e escreve a ficha.
5. Escreva `/touch-agentes:diretor` para abrir o primeiro ciclo.

**No Claude Code**

```bash
git clone https://github.com/Touchworks-Consulting/touch-agentes.git
claude --plugin-dir ./touch-agentes/touch-agentes
```

## A trava de publicação

<img src="imagens/trava.png" alt="A Lumi ao lado de uma gráfica com cadeado. O time monta, quem publica é você." width="100%">

Uma trava barra as ferramentas do Meta Ads que colocam anúncio no ar. Mudar a verba, copiar campanha ou impulsionar post pede a sua confirmação. Publicar é sempre com você, no Gerenciador de Anúncios.

A trava funciona no Cowork e no Claude Code. No chat comum ela não existe: lá, bloqueie também a ferramenta de ativar anúncios na página do conector.

## Tem outra empresa?

O time também serve para uma loja, uma imobiliária ou um curso. Crie uma pasta só para esse negócio e, na ficha, responda "outra empresa". O Compliance troca as regras da OAB pelas do Código de Defesa do Consumidor e confere se a peça não mistura a empresa com a advocacia.

## Bom saber

- O Compliance faz uma triagem automática. Não é parecer jurídico, e a decisão é do profissional responsável.
- O time não promete resultado, não publica e não fala com clientes.
- Não coloque dados de clientes nos arquivos do ciclo.
- Para pesquisar e montar campanhas, você precisa de uma conta de anúncios ativa e de uma Página no Facebook.

## Direitos

© 2026 Touchworks. Todos os direitos reservados. Você pode baixar e usar o plugin no seu próprio negócio. Para redistribuir, vender ou publicar uma versão modificada, fale com a Touchworks.

A Lumi é uma personagem original da Touch Academy. Claude e Cowork são marcas da Anthropic, PBC. Meta, Facebook, Instagram e WhatsApp são marcas da Meta. Canva, Google Drive e Higgsfield pertencem aos seus donos. Sem vínculo com a OAB.
