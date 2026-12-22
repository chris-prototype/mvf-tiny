export PYTHONPATH="/workspaces/mvf-tiny:$PYTHONPATH"

# aliases
# run alias in the shell to view

# pytest is configured in pyproject.toml
alias pt='pytest'
alias p='python'
alias c='clear'
alias gha='gh auth status'

# run individual tools
alias rcf='ruff check --fix'
alias rf='ruff format .'
alias tc='ty check'

# run all tools which are in .pre-commit-config.yaml
alias pcr='pre-commit run --all-files'

# put in ~/.bashrc to have access for every shell
# if [ -f "/workspaces/mvf-tiny/h.sh" ]; then
#   . "/workspaces/mvf-tiny/h.sh"
# fi
