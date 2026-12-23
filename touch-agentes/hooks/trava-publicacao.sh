#!/bin/sh
# Trava de publicação do time de agentes. Lê o pedido de ferramenta (JSON) na entrada padrão.
# Negar: colocar no ar e aplicar recomendação. Perguntar: verba, cópia e impulsionamento. O resto segue as permissões normais.
entrada=$(cat | tr -d '\n\\ ')

responder() {
  printf '{"hookSpecificOutput":{"hookEventName":"PreToolUse","permissionDecision":"%s","permissionDecisionReason":"%s"}}\n' "$1" "$2"
  exit 0
}

ferramenta=$(printf '%s' "$entrada" | sed -n 's/.*"tool_name":"\([^"]*\)".*/\1/p')

case "$ferramenta" in
  *__ads_activate_entity)
    responder deny "Publicar é decisão do advogado, feita por ele no Gerenciador de Anúncios. O time deixa a campanha pronta e para aqui." ;;
  *__ads_apply_recommendation)
    responder deny "Recomendações da Meta mudam campanhas no ar. Leve a sugestão ao advogado em vez de aplicar." ;;
  *__ads_boost_ig_post)
    responder ask "Impulsionar um post cria um anúncio com verba. Confirme público, valor e prazo antes." ;;
  *__ads_duplicate_entity)
    responder ask "Copiar uma campanha pode levar a verba junto. Confirme a origem e o destino." ;;
  *__ads_update_entity)
    if printf '%s' "$entrada" | grep -Eq '"status":"ACTIVE"'; then
      responder deny "Ativar é decisão do advogado, feita por ele no Gerenciador de Anúncios."
    fi
    if printf '%s' "$entrada" | grep -Eq '"(daily_budget|lifetime_budget|spend_cap|budget_schedule_specs)"'; then
      responder ask "Esta mudança mexe na verba. Confira o valor (a Meta usa centavos) antes de permitir."
    fi ;;
esac
exit 0
