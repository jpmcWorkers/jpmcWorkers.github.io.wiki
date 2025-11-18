# Content Editor Setup

### Two Ways to Edit Content

You can edit content in two ways:

#### Option 1: Edit on GitHub (Easiest)

No setup required! Just edit files directly on GitHub:

1. Go to the file you want to edit on GitHub
2. Click the pencil icon (✏️) to edit
3. Make your changes
4. Commit the changes
5. Create a pull request

**Best for:** Quick edits, small changes, non-technical users

#### Option 2: Edit Locally (More Control)

Edit files on your computer with a code editor:

1. Clone the repository
2. Install a code editor
3. Make changes locally
4. Test changes
5. Push to GitHub

**Best for:** Larger edits, multiple files, previewing changes

### Editing on GitHub

#### Step 1: Find the File

1. Go to `https://github.com/jpmcWorkers/workers.github.io`
2. Navigate to the file you want to edit
   - Newsletters: `src/pages/newsletters/`
   - Resources: `src/pages/content/`

#### Step 2: Edit the File

1. Click the pencil icon (✏️) in the top right
2. Make your changes in the editor
3. Scroll down to "Commit changes"
4. Write a brief description of your changes
5. Click "Commit changes"

#### Step 3: Create a Pull Request

1. After committing, you'll see a banner suggesting a pull request
2. Click "Compare & pull request"
3. Fill in the description
4. Click "Create pull request"

Your changes will be reviewed and merged!

### Editing Locally

#### Step 1: Install Prerequisites

You'll need:
- **Git** - [Download here](https://git-scm.com/)
- **A code editor** - We recommend [VS Code](https://code.visualstudio.com/) (free)

#### Step 2: Clone the Repository

1. Open a terminal (Command Prompt on Windows, Terminal on Mac)
2. Navigate to where you want the project:
```bash
cd ~/Documents  # or wherever you want it
```

3. Clone the repository:
```bash
git clone https://github.com/jpmcWorkers/workers.github.io.git
cd workers.github.io
```

#### Step 3: Install VS Code (Recommended)

1. Download VS Code from [code.visualstudio.com](https://code.visualstudio.com/)
2. Install it
3. Open the project folder in VS Code:
   - File → Open Folder
   - Select the `workers.github.io` folder

#### Step 4: Install Markdown Extension

VS Code has built-in Markdown support, but you can enhance it:

1. Open VS Code
2. Click the Extensions icon (or press `Ctrl+Shift+X`)
3. Search for "Markdown All in One"
4. Click Install

### File Organization

Content files are organized like this:

```
src/pages/
├── newsletters/          # Newsletter files
│   ├── 2025-05.md
│   ├── 2025-06.md
│   └── ...
└── content/              # Resource pages
    ├── qa.md
    ├── mission.md
    └── ...
```