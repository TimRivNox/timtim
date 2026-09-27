#!/usr/bin/env bash
# TimTim - SessionStart-hook.
# Geeft Claude bij elke start het profiel van de cursist en de actieve conda-environment mee.
# Draait in Git Bash (Windows) of bash (macOS/Linux). Faalt nooit hard: bij een fout gewoon stoppen.

PROFIEL="$HOME/.claude/timtim/profiel.md"
INPUT="$(cat 2>/dev/null)"
case "$INPUT" in
  *'"source":"startup"'*|*'"source": "startup"'*) BRON="startup" ;;
  *) BRON="anders" ;;
esac

# Tekst veilig in een JSON-string zetten: \ " tab en CR weg, nieuwe regels als \n.
json_escape() {
  tr -d '\r' | sed -e 's/\\/\\\\/g' -e 's/"/\\"/g' -e 's/\t/ /g' | awk '{printf "%s\\n", $0}'
}

CONTEXT="TimTim-sessie-info (automatisch meegegeven door de TimTim-plugin)."

if [ -f "$PROFIEL" ]; then
  CONTEXT="$CONTEXT
Profiel van de cursist ($PROFIEL):
$(cat "$PROFIEL")"
else
  CONTEXT="$CONTEXT
Er is nog GEEN profiel. Stel in je eerste antwoord kort voor om /timtim:profiel te typen (5 vragen, 2 minuten), zodat je je uitleg kan afstemmen. Ga tot dan uit van: niveau beginner, prompttips aan."
fi

ENV="${CONDA_DEFAULT_ENV:-}"
if [ -z "$ENV" ]; then
  CONTEXT="$CONTEXT
Conda: er is geen conda-environment actief in de terminal waaruit Claude Code gestart werd."
  WAARSCHUWING="TimTim: er is geen conda-environment actief. Stop Claude Code (/exit), typ conda activate syntra-ds en start claude opnieuw."
elif [ "$ENV" != "syntra-ds" ]; then
  CONTEXT="$CONTEXT
Conda: de actieve environment is '$ENV', niet de cursus-environment syntra-ds."
  WAARSCHUWING="TimTim: de actieve conda-environment is '$ENV'. Voor de lessen: /exit, conda activate syntra-ds, en start claude opnieuw."
else
  CONTEXT="$CONTEXT
Conda: syntra-ds is actief (goed)."
  WAARSCHUWING=""
fi

printf '{"hookSpecificOutput":{"hookEventName":"SessionStart","additionalContext":"%s"}' "$(printf '%s' "$CONTEXT" | json_escape)"
if [ -n "$WAARSCHUWING" ] && [ "$BRON" = "startup" ]; then
  printf ',"systemMessage":"%s"' "$(printf '%s' "$WAARSCHUWING" | json_escape | sed 's/\\n$//')"
fi
printf '}\n'
exit 0
