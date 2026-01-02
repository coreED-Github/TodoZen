# School Admission Management System - User Guide

## Overview

A professional, menu-driven CLI for managing school student admissions. This system transforms the TodoZen Phase I architecture into a form-based student registration tool.

## Features

✅ **Menu-Driven Interface**: No command typing, just select numbers
✅ **Interactive Forms**: Step-by-step prompts for all data entry
✅ **Professional Output**: Colored terminal with tables
✅ **State-Based Navigation**: Clear flow from start → menu → actions
✅ **Input Validation**: No empty names, proper error handling
✅ **Keyboard Shortcuts**: Numbers (1-5, 0) and letters (a/l/u/c/d)

## Running the Application

```bash
cd C:\Users\CBM\Desktop\TodoZen
uv sync  # If not already installed
uv run python -m src.main_school
```

## User Interface Flow

### 1. Start Screen

```
╔═══════════════════════════════════════════════╗
║  🎓 School Admission Management System       ║
╚═══════════════════════════════════════════════╝

Welcome! What would you like to do?

  1 → Let's go! (Start managing admissions)
  0 → Exit

Your choice:
```

**Input Options**:
- `1` - Enter admission management
- `0` - Exit application

### 2. Main Menu

```
═══ Admission Management ═══

  1 / a → Add Student
  2 / l → List Students
  3 / u → Update Student
  4 / c → Complete Admission
  5 / d → Delete Student
  0 → Exit

Select action:
```

**Shortcuts**:
- Numbers: `1`, `2`, `3`, `4`, `5`, `0`
- Letters: `a` (add), `l` (list), `u` (update), `c` (complete), `d` (delete)

### 3. Add Student (Interactive Form)

```
➕ Add New Student(s)

Enter student full name: Ali Ahmed
Enter class/grade: Grade 5
✓ Student added successfully!
  → ID: 1 | Name: Ali Ahmed | Class: Grade 5

Add another student? (y/n): y

Enter student full name: Saira Khan
Enter class/grade: Grade 3
✓ Student added successfully!
  → ID: 2 | Name: Saira Khan | Class: Grade 3

Add another student? (y/n): n
↩ Returning to main menu...
```

**Flow**:
1. Prompt for student name (free text, not interpreted as command)
2. Prompt for class/grade
3. Auto-generate admission ID
4. Ask if user wants to add another student
5. Repeat or return to menu

### 4. List Students (Table View)

```
📋 Registered Students

Serial   Name                     Class      ID         Status
──────────────────────────────────────────────────────────────────────
1        Ali Ahmed                Grade 5    1          ○ Pending
2        Saira Khan               Grade 3    2          ○ Pending
3        Kamran Ali               Grade 8    3          ✓ Admitted
──────────────────────────────────────────────────────────────────────
```

**Table Columns**:
- Serial: Sequential number (1, 2, 3...)
- Name: Student full name
- Class: Grade/class
- ID: Auto-generated admission ID
- Status: Pending (yellow) or Admitted (green)

### 5. Update Student

```
✏️  Update Student Details

[Shows table of all students]

Enter serial number to update: 2
Enter new name (or press Enter to keep):
Enter new class (or press Enter to keep): Grade 4
✓ Student updated successfully!
```

**Flow**:
1. Display current students table
2. Prompt for serial number (from table)
3. Prompt for new name (optional - press Enter to keep current)
4. Prompt for new class (optional - press Enter to keep current)
5. Update and confirm

### 6. Complete Admission

```
✓ Complete Admission

[Shows table of all students]

Enter serial number to mark as admitted: 1
✓ Admission completed! Student marked as ADMITTED.
```

**Flow**:
1. Display current students table
2. Prompt for serial number
3. Mark student as "Admitted" (green status)
4. Confirm success

### 7. Delete Student

```
🗑️  Delete Student Record

[Shows table of all students]

Enter serial number to delete: 3
⚠ Are you sure you want to delete this record? (y/n): y
✓ Student record deleted successfully!
```

**Flow**:
1. Display current students table
2. Prompt for serial number
3. Ask for confirmation
4. Delete if confirmed, cancel if not

## Example Complete Session

```bash
$ uv run python -m src.main_school

╔═══════════════════════════════════════════════╗
║  🎓 School Admission Management System       ║
╚═══════════════════════════════════════════════╝

Welcome! What would you like to do?

  1 → Let's go! (Start managing admissions)
  0 → Exit

Your choice: 1

═══ Admission Management ═══

  1 / a → Add Student
  2 / l → List Students
  3 / u → Update Student
  4 / c → Complete Admission
  5 / d → Delete Student
  0 → Exit

Select action: 1

➕ Add New Student(s)

Enter student full name: Ali Ahmed
Enter class/grade: Grade 5
✓ Student added successfully!
  → ID: 1 | Name: Ali Ahmed | Class: Grade 5

Add another student? (y/n): y

Enter student full name: Saira Khan
Enter class/grade: Grade 3
✓ Student added successfully!
  → ID: 2 | Name: Saira Khan | Class: Grade 3

Add another student? (y/n): n
↩ Returning to main menu...

═══ Admission Management ═══

  1 / a → Add Student
  2 / l → List Students
  3 / u → Update Student
  4 / c → Complete Admission
  5 / d → Delete Student
  0 → Exit

Select action: 2

📋 Registered Students

Serial   Name                     Class      ID         Status
──────────────────────────────────────────────────────────────────────
1        Ali Ahmed                Grade 5    1          ○ Pending
2        Saira Khan               Grade 3    2          ○ Pending
──────────────────────────────────────────────────────────────────────

═══ Admission Management ═══

Select action: 4

✓ Complete Admission

📋 Registered Students

Serial   Name                     Class      ID         Status
──────────────────────────────────────────────────────────────────────
1        Ali Ahmed                Grade 5    1          ○ Pending
2        Saira Khan               Grade 3    2          ○ Pending
──────────────────────────────────────────────────────────────────────

Enter serial number to mark as admitted: 1
✓ Admission completed! Student marked as ADMITTED.

Select action: l

📋 Registered Students

Serial   Name                     Class      ID         Status
──────────────────────────────────────────────────────────────────────
1        Ali Ahmed                Grade 5    1          ✓ Admitted
2        Saira Khan               Grade 3    2          ○ Pending
──────────────────────────────────────────────────────────────────────

Select action: 0

👋 Thank you for using School Admission System!
```

## Key Differences from Original CLI

### ❌ Old Behavior (Command-Based)
```
todozen> add Ali Ahmed
✗ Error: Unknown command: Ali
```

### ✅ New Behavior (Form-Based)
```
Enter student full name: Ali Ahmed
Enter class/grade: Grade 5
✓ Student added successfully!
```

## Features

### ✅ No Command Typing
- Users never type "add", "delete", etc. with arguments
- All input is either menu navigation (numbers) or form data (text)
- Text input like "Ali", "Saira" is treated as student data, not commands

### ✅ Professional Table Output
- Colored headers and borders
- Serial numbers for easy selection
- Status indicators (○ Pending, ✓ Admitted)
- Clean alignment and spacing

### ✅ Interactive Forms
- Step-by-step prompts
- Clear instructions for each field
- Validation with error messages
- Confirmation dialogs for destructive actions

### ✅ State-Based Navigation
- Start Screen → Main Menu → Action → Return to Menu
- Clear entry and exit points
- Ctrl+C returns to previous menu (not immediate exit)

### ✅ Keyboard Shortcuts
- **Numbers**: 1-5 for actions, 0 for exit
- **Letters**: a (add), l (list), u (update), c (complete), d (delete)
- **Both work**: Users can choose their preference

## Architecture

**Reuses Clean Architecture**:
- Domain layer: `Todo` entity (stores student data in description field)
- Application layer: Same use cases (AddTodo, ListTodos, etc.)
- Infrastructure: Same in-memory repository
- CLI: Custom menu-driven interface

**Data Format**:
- Student data stored as: `"Name: Ali Ahmed | Class: Grade 5"`
- Parsed for display in table format
- ID auto-generated (same as todo system)

## No Errors Anymore!

### Problem Solved
- ❌ Before: `add Ali` → "Unknown command: Ali"
- ✅ Now: Numbers control navigation, text is student data

### Form-Based Input
- All text input collected via prompts
- No command parsing of student names
- Professional admission workflow

## Installation

Same as TodoZen Phase I:

```bash
cd C:\Users\CBM\Desktop\TodoZen
uv sync
uv run python -m src.main_school
```

## Benefits

1. **Professional UX**: Form-based like real admission software
2. **No Command Errors**: Text is data, numbers navigate
3. **Colored Output**: Green for success, red for errors, cyan for info
4. **Easy Selection**: Serial numbers instead of IDs
5. **Confirmation Dialogs**: Prevents accidental deletions
6. **Clean Architecture**: Reuses existing TodoZen layers

---

**Status**: ✅ Ready to run!
**File**: `src/main_school.py`
**Run**: `uv run python -m src.main_school`
