export PYTHONPATH="/workspaces/mvf-tiny:$PYTHONPATH"

pir(){
  pip install -r r.txt
}

alias p='python'

# pytest is configured in pyproject.toml
alias py='pytest'

alias c='clear'

alias gha='gh auth status'
