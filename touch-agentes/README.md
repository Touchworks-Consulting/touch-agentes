# touch-agentes

Time de agentes de marketing para escritórios de advocacia. Material do curso "Time de agentes de marketing para escritórios", da Touch Academy.

## O que vem dentro

| Papel | Onde está | O que entrega |
| --- | --- | --- |
| Diretor | skill `diretor`, roda na própria conversa | Coordena o ciclo e leva três decisões ao advogado |
| Espião | agente `espiao` | `01-dossie.md` |
| Copy | agente `copy` | `02-roteiros.md` |
| Compliance OAB | agente `compliance-oab` | `03-parecer.md` |
| Editor | agente `editor` | vídeos em `04-criativos/` |
| Gestor de Tráfego | agente `gestor-trafego` | `05-campanha.md` e a campanha sem publicar |
| Analista | agente `analista` | `06-relatorio.md` |

O Diretor é uma skill, e não um agente separado, porque só a conversa principal consegue parar e esperar a sua resposta.

## Instalar no Claude Cowork

1. Abra a página de plugins do Claude: Personalizar, depois Plugins (em inglês, Customize e Plugins).
2. Escolha Adicionar, depois Enviar plugin (Add, Upload plugin), e selecione `touch-agentes.zip`.
3. Conecte à parte os serviços que for usar: Meta Ads, Google Drive, Canva, Higgsfield e o seu CRM. O plugin não pede senha nem chave.
4. Comece uma tarefa nova no Cowork, escolha a pasta do escritório e escreva `/touch-agentes:posicionamento-escritorio`.
5. Depois, `/touch-agentes:diretor` abre o primeiro ciclo.

No Claude Code: `claude --plugin-dir ./touch-agentes`.

## Usar em outra empresa

O time também serve para um negócio que não é o escritório, como uma loja ou um curso. Crie uma pasta separada para ele, rode `/touch-agentes:posicionamento-escritorio` lá dentro e responda "outra empresa". O Compliance deixa de aplicar as regras da OAB e passa a conferir propaganda enganosa (Código de Defesa do Consumidor) e se a peça mistura a empresa com a advocacia, o que a OAB não permite.

## A trava de publicação

O arquivo `hooks/trava-publicacao.sh` barra as ferramentas do Meta Ads que colocam anúncio no ar, seja qual for o nome dado ao conector. Mudança de verba, cópia de campanha e impulsionamento de post pedem a sua confirmação. Publicar é sempre com você, no Gerenciador de Anúncios.

A trava vale no Cowork e no Claude Code, onde os hooks funcionam. No chat comum ela não existe: por isso, bloqueie também a ferramenta de ativar anúncios na página do conector.

## Limites

- O Compliance OAB faz triagem automática. A decisão é do advogado responsável.
- O time não promete resultado, não publica e não fala com clientes.
