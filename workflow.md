list
- delete session
- kill others except active
- show zoom percentage


# Development Workflow Guide

A comprehensive guide for navigating your development workflow using **Neovim (LazyVim)**, **tmux**, and **CLI tools**.

---

## Table of Contents

1. [Quick Reference](#quick-reference)
2. [Tmux - Terminal Multiplexer](#tmux---terminal-multiplexer)
3. [Neovim with LazyVim](#neovim-with-lazyvim)
4. [Navigation with Flash.nvim](#navigation-with-flashnvim)
5. [File Management](#file-management)
6. [Workflow Examples](#workflow-examples)
7. [Productivity Plugins & Tools](#productivity-plugins--tools)
8. [Troubleshooting](#troubleshooting)

---

## Quick Reference

| Action | Shortcut |
|--------|----------|
| **Tmux prefix** | `Ctrl+b` (default) or `Ctrl+a` (recommended) |
| **New tmux session** | `tmux new -s <name>` |
| **Switch session** | `<prefix> s` |
| **Split horizontal** | `<prefix> "` |
| **Split vertical** | `<prefix> %` |
| **Neovim leader** | `<Space>` |
| **Find files** | `<Space>ff` |
| **Find text** | `<Space>sg` |
| **File explorer** | `<Space>e` |
| **Flash jump** | `s` |
| **Save file** | `:w` or `<Space>w` |
| **Quit** | `:q` or `<Space>q` |

---

## Tmux - Terminal Multiplexer

### Starting Tmux

```bash
# Create a new named session
tmux new -s project-name

# Attach to existing session
tmux attach -t project-name

# List all sessions
tmux ls

# Kill a session
tmux kill-session -t project-name
```

### Session Management

| Shortcut | Action |
|----------|--------|
| `<prefix> s` | List and switch sessions |
| `<prefix> $` | Rename current session |
| `<prefix> d` | Detach from session |
| `<prefix> (` | Previous session |
| `<prefix> )` | Next session |

### Window Management

| Shortcut | Action |
|----------|--------|
| `<prefix> c` | Create new window |
| `<prefix> ,` | Rename current window |
| `<prefix> n` | Next window |
| `<prefix> p` | Previous window |
| `<prefix> 0-9` | Switch to window by number |
| `<prefix> w` | List windows |
| `<prefix> &` | Kill current window |

### Pane Management

| Shortcut | Action |
|----------|--------|
| `<prefix> %` | Split vertically |
| `<prefix> "` | Split horizontally |
| `<prefix> arrow` | Navigate between panes |
| `<prefix> z` | Toggle pane zoom (fullscreen) |
| `<prefix> x` | Kill current pane |
| `<prefix> {` | Move pane left |
| `<prefix> }` | Move pane right |
| `<prefix> q` | Show pane numbers |
| `<prefix> o` | Cycle through panes |

### Recommended Tmux Workflow

```
┌─────────────────────────────────────────────────────────────┐
│ Session: my-project                                         │
├─────────────────────────────────────────────────────────────┤
│ Window 1: code     │ Window 2: server  │ Window 3: tools   │
│ ┌─────────────────┐│ ┌───────────────┐ │ ┌───────────────┐ │
│ │                 ││ │               │ │ │   lazygit     │ │
│ │     nvim        ││ │  dev server   │ │ ├───────────────┤ │
│ │                 ││ │  (running)    │ │ │   htop/btop   │ │
│ └─────────────────┘│ └───────────────┘ │ └───────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

---

## Neovim with LazyVim

### Opening Projects

```bash
# Open current directory
nvim .

# Open specific file
nvim filename.py

# Open multiple files
nvim file1.py file2.py

# Open at specific line
nvim +42 filename.py
```

### Essential LazyVim Keymaps

#### File Operations

| Shortcut | Action |
|----------|--------|
| `<Space>ff` | Find files (Telescope) |
| `<Space>fr` | Recent files |
| `<Space>fg` | Find in git files |
| `<Space>fb` | Browse buffers |
| `<Space>e` | Toggle file explorer (Neo-tree) |
| `<Space>E` | Focus file explorer |

#### Search & Navigation

| Shortcut | Action |
|----------|--------|
| `<Space>sg` | Grep (search text in project) |
| `<Space>sw` | Search current word |
| `<Space>ss` | Search symbols |
| `<Space>/` | Search in current buffer |
| `gd` | Go to definition |
| `gr` | Go to references |
| `K` | Hover documentation |
| `<Space>ca` | Code actions |

#### Buffer Management

| Shortcut | Action |
|----------|--------|
| `<S-h>` | Previous buffer |
| `<S-l>` | Next buffer |
| `<Space>bd` | Delete buffer |
| `<Space>bo` | Delete other buffers |
| `<Space>,` | Switch buffer (picker) |

#### Window Management

| Shortcut | Action |
|----------|--------|
| `<Space>-` | Split window below |
| `<Space>\|` | Split window right |
| `<Ctrl>h/j/k/l` | Navigate windows |
| `<Space>wd` | Delete window |
| `<Space>wm` | Maximize window |

#### Saving & Quitting

| Shortcut | Action |
|----------|--------|
| `<Space>w` or `:w` | Save file |
| `<Space>q` or `:q` | Quit |
| `:wq` or `ZZ` | Save and quit |
| `:qa` | Quit all |
| `:wa` | Save all |
| `:q!` | Quit without saving |

---

## Navigation with Flash.nvim

Flash.nvim provides lightning-fast navigation within files.

### Basic Flash Commands

| Shortcut | Action |
|----------|--------|
| `s` | Flash jump (search and jump) |
| `S` | Flash Treesitter (structural jump) |
| `r` | Remote flash (in operator pending) |
| `R` | Treesitter search |
| `<c-s>` | Toggle flash search |

### How to Use Flash

1. Press `s` to activate flash
2. Type 1-2 characters you want to jump to
3. Labels appear on all matches
4. Press the label character to jump

**Example:**
```
Press: s → f → u → [label]
Jumps to any "fu" occurrence (like "function")
```

### Flash in Different Modes

```
Normal mode:  s{char}{char}  → Jump to location
Visual mode:  s{char}{char}  → Extend selection to location
Operator:     d s{char}{char} → Delete to location
              y s{char}{char} → Yank to location
```

---

## File Management

### Neo-tree (File Explorer)

| Shortcut | Action |
|----------|--------|
| `<Space>e` | Toggle explorer |
| `a` | Add file/folder |
| `d` | Delete |
| `r` | Rename |
| `c` | Copy |
| `m` | Move |
| `y` | Copy name |
| `Y` | Copy relative path |
| `p` | Paste |
| `/` | Filter |
| `H` | Toggle hidden files |

### Oil.nvim (Alternative File Manager)

If you have oil.nvim installed:

| Shortcut | Action |
|----------|--------|
| `-` | Open parent directory |
| `<CR>` | Select entry |
| `g.` | Toggle hidden |
| `g\` | Toggle trash |

---

## Workflow Examples

### Example 1: Starting a New Coding Session

```bash
# 1. Create or attach to tmux session
tmux new -s myproject

# 2. Set up windows
<prefix> c              # Create window for code
<prefix> ,              # Rename to "code"
<prefix> c              # Create window for server
<prefix> ,              # Rename to "server"
<prefix> c              # Create window for git/tools
<prefix> ,              # Rename to "tools"

# 3. In code window, open nvim
nvim .

# 4. In server window, start dev server
uv run main.py         # or npm run dev, etc.

# 5. In tools window, open lazygit
lazygit
```

### Example 2: Navigating a Large Codebase

```
1. <Space>ff         → Find file by name
2. <Space>sg         → Search for text across project
3. gd                → Jump to function definition
4. gr                → Find all references
5. <C-o>             → Jump back to previous location
6. <C-i>             → Jump forward
```

### Example 3: Quick Edit Workflow

```
1. s + "de"          → Flash to "def" keyword
2. ciw               → Change word under cursor
3. <Esc>             → Back to normal mode
4. <Space>w          → Save
5. <S-l>             → Next buffer
```

---

## Productivity Plugins & Tools

### 1. Sesh - Smart Session Manager

[Sesh](https://github.com/joshmedeski/sesh) is a powerful tmux session manager that integrates with zoxide for smart directory navigation.

#### Installation

```bash
# macOS
brew install joshmedeski/sesh/sesh

# Arch Linux
yay -S sesh

# From source
go install github.com/joshmedeski/sesh@latest
```

#### Configuration

Add to your `~/.config/sesh/sesh.toml`:

```toml
[[session]]
name = "dotfiles"
path = "~/.config"
startup_command = "nvim ."

[[session]]
name = "projects"
path = "~/projects"

[default_session]
startup_command = "nvim ."
```

#### Tmux Integration

Add to your `~/.tmux.conf`:

```bash
# Sesh keybinding
bind-key "T" run-shell "sesh connect \"$(
  sesh list --icons | fzf-tmux -p 80%,70% \
    --no-sort --ansi --border-label ' sesh ' --prompt '⚡  ' \
    --header '  ^a all ^t tmux ^g configs ^x zoxide ^d tmux kill ^f find' \
    --bind 'tab:down,btab:up' \
    --bind 'ctrl-a:change-prompt(⚡  )+reload(sesh list --icons)' \
    --bind 'ctrl-t:change-prompt(🪟  )+reload(sesh list -t --icons)' \
    --bind 'ctrl-g:change-prompt(⚙️  )+reload(sesh list -c --icons)' \
    --bind 'ctrl-x:change-prompt(📁  )+reload(sesh list -z --icons)' \
    --bind 'ctrl-f:change-prompt(🔎  )+reload(fd -H -d 2 -t d -E .Trash . ~)' \
    --bind 'ctrl-d:execute(tmux kill-session -t {2..})+change-prompt(⚡  )+reload(sesh list --icons)'
)\""
```

#### Usage

```bash
# Connect to session (creates if doesn't exist)
sesh connect project-name

# List sessions
sesh list

# In tmux, press <prefix> T for fuzzy session picker
```

### 2. Zoxide - Smarter cd

[Zoxide](https://github.com/ajeetdsouza/zoxide) learns your most used directories.

#### Installation

```bash
# Arch Linux
sudo pacman -S zoxide

# macOS
brew install zoxide
```

#### Configuration

Add to `~/.zshrc`:

```bash
eval "$(zoxide init zsh)"

# Alias cd to z
alias cd="z"
```

#### Usage

```bash
z project      # Jump to most frequent "project" directory
zi             # Interactive selection with fzf
z -           # Go to previous directory
```

### 3. Fzf - Fuzzy Finder

[Fzf](https://github.com/junegunn/fzf) is essential for fuzzy finding everywhere.

#### Installation

```bash
# Arch Linux
sudo pacman -S fzf

# macOS
brew install fzf
```

#### Shell Integration

Add to `~/.zshrc`:

```bash
# Enable fzf keybindings
source /usr/share/fzf/key-bindings.zsh
source /usr/share/fzf/completion.zsh

# Custom fzf options
export FZF_DEFAULT_OPTS='
  --height 40%
  --layout=reverse
  --border
  --inline-info
  --color=bg+:#313244,bg:#1e1e2e,spinner:#f5e0dc,hl:#f38ba8
  --color=fg:#cdd6f4,header:#f38ba8,info:#cba6f7,pointer:#f5e0dc
  --color=marker:#f5e0dc,fg+:#cdd6f4,prompt:#cba6f7,hl+:#f38ba8
'

# Use fd for fzf (faster than find)
export FZF_DEFAULT_COMMAND='fd --type f --hidden --follow --exclude .git'
export FZF_CTRL_T_COMMAND="$FZF_DEFAULT_COMMAND"
```

#### Key Bindings

| Shortcut | Action |
|----------|--------|
| `Ctrl+t` | Paste selected file path |
| `Ctrl+r` | Search command history |
| `Alt+c` | cd into selected directory |

### 4. Lazygit - Terminal Git UI

[Lazygit](https://github.com/jesseduffield/lazygit) provides a beautiful terminal UI for git.

#### Installation

```bash
# Arch Linux
sudo pacman -S lazygit

# macOS
brew install lazygit
```

#### Usage

```bash
lazygit        # Open in current repo
lg             # Common alias
```

#### Key Bindings (in lazygit)

| Shortcut | Action |
|----------|--------|
| `space` | Stage/unstage file |
| `c` | Commit |
| `P` | Push |
| `p` | Pull |o
| `b` | Branches |
| `s` | Stash |
| `?` | Help |

### 5. Ripgrep - Fast Search

[Ripgrep](https://github.com/BurntSushi/ripgrep) is used by Telescope for grep.

#### Installation

```bash
# Arch Linux
sudo pacman -S ripgrep

# macOS
brew install ripgrep
```

### 6. Fd - Fast Find

[Fd](https://github.com/sharkdp/fd) is a faster alternative to find.

#### Installationo

```bash
# Arch Linux
sudo pacman -S fd

# macOS
brew install fd
```

### 7. Delta - Better Git Diffs

[Delta](https://github.com/dandavison/delta) provides syntax highlighting for git diffs.

#### Installation

```bash
# Arch Linux
sudo pacman -S git-delta

# macOS
brew install git-delta
```

#### Configuration

Add to `~/.gitconfig`:

```ini
[core]
    pager = delta

[interactive]
    diffFilter = delta --color-only

[delta]
    navigate = true
    light = false
    side-by-side = true
    line-numbers = true

[merge]
    conflictstyle = diff3

[diff]
    colorMoved = default
```

### 8. Bat - Better Cat

[Bat](https://github.com/sharkdp/bat) is cat with syntax highlighting.

#### Installation

```bash
# Arch Linux
sudo pacman -S bat

# macOS
brew install bat
```

#### Usage

```bash
bat file.py              # View with syntax highlighting
bat -p file.py           # Plain (no line numbers)
alias cat="bat"          # Replace cat
```

### 9. Eza - Modern ls

[Eza](https://github.com/eza-community/eza) is a modern replacement for ls.

#### Installation

```bash
# Arch Linux
sudo pacman -S eza

# macOS
brew install eza
```

#### Aliases

Add to `~/.zshrc`:

```bash
alias ls="eza --icons"
alias ll="eza -l --icons"
alias la="eza -la --icons"
alias lt="eza --tree --icons"
```

---

## Complete Configuration Examples

### Tmux Config (`~/.tmux.conf`)

```bash
# Set prefix to Ctrl+a
unbind C-b
set -g prefix C-a
bind C-a send-prefix

# Enable mouse
set -g mouse on

# Start windows and panes at 1
set -g base-index 1
setw -g pane-base-index 1

# Renumber windows on close
set -g renumber-windows on

# Increase history
set -g history-limit 50000

# Better colors
set -g default-terminal "tmux-256color"
set -ag terminal-overrides ",xterm-256color:RGB"

# Reduce escape time (for nvim)
set -sg escape-time 0

# Vim-style pane navigation
bind h select-pane -L
bind j select-pane -D
bind k select-pane -U
bind l select-pane -R

# Easy splits (in current path)
bind | split-window -h -c "#{pane_current_path}"
bind - split-window -v -c "#{pane_current_path}"

# Reload config
bind r source-file ~/.tmux.conf \; display "Config reloaded!"

# Sesh integration
bind-key "T" run-shell "sesh connect \"$(
  sesh list --icons | fzf-tmux -p 80%,70% \
    --no-sort --ansi --border-label ' sesh ' --prompt '⚡  '
)\""
```

### Zsh Config Additions (`~/.zshrc`)

```bash
# Initialize tools
eval "$(zoxide init zsh)"
source /usr/share/fzf/key-bindings.zsh
source /usr/share/fzf/completion.zsh

# Aliases
alias v="nvim"
alias vim="nvim"
alias lg="lazygit"
alias cat="bat"
alias ls="eza --icons"
alias ll="eza -l --icons"
alias la="eza -la --icons"
alias lt="eza --tree --icons"
alias cd="z"

# Quick tmux
alias ta="tmux attach -t"
alias tn="tmux new -s"
alias tl="tmux ls"
alias tk="tmux kill-session -t"

# FZF settings
export FZF_DEFAULT_OPTS='--height 40% --layout=reverse --border'
export FZF_DEFAULT_COMMAND='fd --type f --hidden --follow --exclude .git'
```

---

## Troubleshooting

### Common Issues

**Port already in use:**
```bash
# Find and kill process on port
lsof -i :PORT
kill -9 PID

# Or use fuser
fuser -k PORT/tcp
```

**Tmux colors not working:**
```bash
# Add to .tmux.conf
set -g default-terminal "tmux-256color"
set -ag terminal-overrides ",xterm-256color:RGB"
```

**Neovim slow in tmux:**
```bash
# Add to .tmux.conf
set -sg escape-time 0
```

**Clipboard not working:**
```bash
# Install clipboard tool
# Arch: sudo pacman -S xclip
# macOS: pbcopy/pbpaste built-in

# Add to nvim config
vim.opt.clipboard = "unnamedplus"
```

### Getting Help

| Tool | Help Command |
|------|--------------|
| tmux | `<prefix> ?` or `man tmux` |
| nvim | `:help` or `<Space>sh` |
| lazygit | `?` |
| fzf | `man fzf` |

---

## Quick Start Checklist

- [ ] Install tmux, neovim, and essential tools
- [ ] Configure tmux with custom prefix and keybindings
- [ ] Set up LazyVim or your preferred Neovim distribution
- [ ] Install sesh and configure session management
- [ ] Install zoxide for smart directory navigation
- [ ] Configure fzf with custom options
- [ ] Set up aliases in your shell config
- [ ] Practice the workflow daily!

---

*Happy coding! 🚀*
