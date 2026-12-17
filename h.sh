export PYTHONPATH="/workspaces/mvf-tiny:$PYTHONPATH"

pir(){
  pip install -r r.txt
}

alias p='python'

# pytest is configured in pyproject.toml
alias py='pytest'
alias c='clear'
alias gha='gh auth status'

# run in this order via pre-commit or manually
alias rcf='ruff check --fix'
alias rf='ruff format .'
alias tc='ty check'


# put in ~/.bashrc to have access for every shell

# if [ -f "/workspaces/mvf-tiny/h.sh" ]; then
#   . "/workspaces/mvf-tiny/h.sh"
# fi
