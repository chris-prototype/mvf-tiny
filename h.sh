export PYTHONPATH="/workspaces/mvf-tiny:$PYTHONPATH"

pir(){
  pip install -r r.txt
}

alias p='python'

# pytest is configured in pyproject.toml
alias py='pytest'

alias c='clear'

alias gha='gh auth status'


# put in ~/.bashrc to have access for every shell

# if [ -f "/workspaces/mvf-tiny/h.sh" ]; then
#   . "/workspaces/mvf-tiny/h.sh"
# fi
