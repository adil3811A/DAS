# Ctrl+Tab fails with "command 'workbench.action.quickOpenPreviousRecentlyUsedEditorInGroup' not found"

## Summary
Pressing Ctrl+Tab to switch between open files does nothing except show an error notification:

```
command 'workbench.action.quickOpenPreviousRecentlyUsedEditorInGroup' not found
```

The default Ctrl+Tab keybinding points to a command that RSCode does not register. Overriding it in the user `keybindings.json` has no effect either.

## Steps to reproduce
1. Open RSCode with two or more files open in the editor.
2. Press Ctrl+Tab.

## Expected behavior
The recently used editors picker opens and lets me switch to another open file, as in VS Code.

## Actual behavior
No file switch happens. A warning notification appears:
`command 'workbench.action.quickOpenPreviousRecentlyUsedEditorInGroup' not found`

## What I tried
I added this `~/.rscode/User/keybindings.json`, then fully quit and restarted RSCode:

```json
[
    { "key": "ctrl+tab",       "command": "-workbench.action.quickOpenPreviousRecentlyUsedEditorInGroup" },
    { "key": "ctrl+shift+tab", "command": "-workbench.action.quickOpenLeastRecentlyUsedEditorInGroup" },
    { "key": "ctrl+tab",       "command": "workbench.action.nextEditor" },
    { "key": "ctrl+shift+tab", "command": "workbench.action.previousEditor" }
]
```

The same error still appears after the restart. So there seem to be two problems:
1. The default Ctrl+Tab binding calls a command that isn't registered.
2. User keybindings in `~/.rscode/User/keybindings.json` don't seem to be applied, or they can't override this shortcut.

## Related
This looks like the same kind of problem as #312, where Ctrl+= and Ctrl+- show "command 'workbench.action.zoomIn' not found" on Linux.

## Environment
- RSCode 1.151.0 (package `rscode-1.151.0.4-1797560223.x86_64`)
- Commit: 6d6457b7c928199d3fdfd314746831e583402d10
- Build date: 2026-12-18T02:15:29.413Z
- OS: Fedora Linux 45 (Workstation Edition), GNOME on Wayland
