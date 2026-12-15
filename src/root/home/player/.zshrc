export SHELL=/bin/zsh
export PATH=/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin
export LANG=C.UTF-8 EDITOR=nano
HISTFILE=~/.history
HISTSIZE=2000
SAVEHIST=1000
setopt hist_ignore_dups interactive_comments
bindkey -e
bindkey '^[[3~' delete-char
alias ll='ls -lah --color=auto' la='ls -A' ls='ls --color=auto' ..='cd ..' cls=clear fastfetch=fetch python=python3
alias poweroff='echo off >/run/session-action' reboot='echo restart >/run/session-action'
PROMPT='%B%F{yellow}%n%f@%F{cyan}%m%f%b  %F{white}%~%f  %(?.%F{green}.%F{red})❯%f '
source /usr/share/zsh/plugins/zsh-syntax-highlighting/zsh-syntax-highlighting.zsh
[[ -n "$DISPLAY" ]] && fetch
alias chess='szach chess'
