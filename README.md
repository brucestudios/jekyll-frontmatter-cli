# Jekyll Frontmatter CLI

A command-line utility for managing frontmatter in Jekyll markdown files. Easily add, update, or delete frontmatter properties across multiple files.

## Features

- **Add** frontmatter properties to markdown files
- **Update** existing frontmatter properties
- **Delete** specific frontmatter properties
- Support for common Jekyll frontmatter: title, date, layout, tags, category, permalink
- Works with single files or glob patterns
- Preserves existing content and formatting
- Handles files with or without existing frontmatter

## Installation

### Option 1: Install via pip (coming soon)
```bash
pip install jekyll-frontmatter-cli
```

### Option 2: Clone and install locally
```bash
git clone https://github.com/yourusername/jekyll-frontmatter-cli.git
cd jekyll-frontmatter-cli
pip install -e .
```

### Option 3: Direct usage
```bash
python jekyll_frontmatter.py [command] [options] <files>
```

## Usage

### Add frontmatter properties
```bash
jekyll-frontmatter add --title "My Blog Post" --date "2026-05-09" --layout "post" --tags "jekyll,cli" post.md
```

### Update existing frontmatter
```bash
jekyll-frontmatter update --tags "python,cli,tool" --category "utilities" *.md
```

### Delete frontmatter properties
```bash
jekyll-frontmatter delete --tags --category old_post.md
```

### Process multiple files
```bash
jekyll-frontmatter add --layout "draft" drafts/*.md
```

## Examples

### Adding frontmatter to a file without existing frontmatter
**Before:**
```markdown
# My Post
This is the content of my post.
```

**After running:**
```bash
jekyll-frontmatter add --title "My Post" --date "2026-05-09" --layout "post" post.md
```

**Result:**
```markdown
---
title: My Post
date: 2026-05-09
layout: post
---
# My Post
This is the content of my post.
```

### Updating existing frontmatter
**Before:**
```markdown
---
title: My Post
date: 2026-05-09
layout: post
---
# My Post
This is the content of my post.
```

**After running:**
```bash
jekyll-frontmatter update --tags "jekyll,blog" --category "updates" post.md
```

**Result:**
```markdown
---
title: My Post
date: 2026-05-09
layout: post
tags:
  - jekyll
  - blog
category: updates
---
# My Post
This is the content of my post.
```

## Requirements

- Python 3.6+
- PyYAML

## License

MIT

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request