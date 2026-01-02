# TodoZen Shortcuts Guide

## Enhanced CLI with Number and Letter Shortcuts

The Phase I CLI now supports keyboard shortcuts for faster command input!

### Shortcuts Summary

| Command  | Full Command         | Number | Letter | Example Usage                  |
|----------|----------------------|--------|--------|--------------------------------|
| Add      | `add <description>`  | `1`    | `a`    | `1 Buy groceries` or `a Buy groceries` |
| List     | `list`               | `2`    | `l`    | `2` or `l`                     |
| Update   | `update <id> <desc>` | `3`    | `u`    | `3 1 New description` or `u 1 New desc` |
| Complete | `complete <id>`      | `4`    | -      | `4 1`                          |
| Delete   | `delete <id>`        | `5`    | -      | `5 1`                          |
| Exit     | `exit`               | `0`    | -      | `0`                            |
| Help     | `help`               | -      | -      | `help`                         |

### Example Session with Shortcuts

```
$ uv run python -m src.main

📋 TodoZen - Phase I
Type 'help' for commands, 'exit' or '0' to quit.
💡 Shortcuts: 1=add, 2=list, 3=update, 4=complete, 5=delete (or a/l/u)

todozen> 1 Buy groceries
✓ Added todo #1: Buy groceries

todozen> a Write documentation
✓ Added todo #2: Write documentation

todozen> 2

📋 Your Todos:

  ○ #1: Buy groceries [pending]
  ○ #2: Write documentation [pending]

todozen> 4 1
✓ Marked todo #1 as completed

todozen> l

📋 Your Todos:

  ✓ #1: Buy groceries [completed]
  ○ #2: Write documentation [pending]

todozen> 3 2 Write comprehensive documentation
✓ Updated todo #2

todozen> u 2 Write detailed documentation
✓ Updated todo #2

todozen> 2

📋 Your Todos:

  ✓ #1: Buy groceries [completed]
  ○ #2: Write detailed documentation [pending]

todozen> 5 1
✓ Deleted todo #1

todozen> 0
👋 Goodbye!
```

### Backward Compatibility

All original commands still work perfectly:

```
todozen> add Buy milk
✓ Added todo #1: Buy milk

todozen> list
📋 Your Todos:
  ○ #1: Buy milk [pending]

todozen> complete 1
✓ Marked todo #1 as completed

todozen> exit
👋 Goodbye!
```

### How It Works

**In `src/cli/parser.py`**:
- Added shortcut mapping dictionary: `{"1": "add", "2": "list", ...}`
- Parser expands shortcuts to full commands before processing
- All existing command logic unchanged

**In `src/main.py`**:
- Added startup hint: `💡 Shortcuts: 1=add, 2=list, 3=update, 4=complete, 5=delete (or a/l/u)`
- Exit handler supports both `exit` and `0`
- All logging and error handling preserved

**In `src/cli/renderer.py`**:
- Updated help text to show shortcuts for each command
- Added pro tip about using shortcuts

### Testing Shortcuts

```bash
# Run application
uv run python -m src.main

# Test number shortcuts
todozen> 1 Test task
todozen> 2
todozen> 4 1
todozen> 0

# Test letter aliases
todozen> a Another task
todozen> l
todozen> u 1 Updated task
todozen> 0

# Test full commands (still work)
todozen> add Full command works
todozen> list
todozen> exit
```

### Changes Made

**Modified Files**:
1. `src/cli/parser.py` - Added shortcut mapping and expansion logic
2. `src/main.py` - Added startup hint, exit shortcut handling
3. `src/cli/renderer.py` - Updated help text with shortcuts

**Lines Changed**: ~15 lines total (minimal, non-breaking changes)

**Compatibility**: ✅ 100% backward compatible (all original commands work)

### Benefits

- ⚡ Faster input for power users (type `1 Task` instead of `add Task`)
- 🎯 Easier to remember (numbers correspond to order in help)
- 📝 Letter aliases for common commands (a/l/u)
- 🔄 Fully backward compatible (no breaking changes)
- 💡 Discoverable via startup hint and help text

---

**Status**: ✅ **Enhancement Complete**

**Ready to test**: `uv run python -m src.main`
