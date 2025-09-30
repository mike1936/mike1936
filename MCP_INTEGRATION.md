# MCP Blog Integration Documentation

## Overview

This repository includes a sophisticated MCP (Model Context Protocol) integration system that automatically updates blog posts in the GitHub profile README. The system supports both automated feed fetching and manual blog post additions.

## Features

- 🔄 **Automated Blog Updates**: Fetches latest posts from configured RSS/Atom feeds
- 📝 **Manual Post Addition**: Add blog posts manually via GitHub Actions
- ⚙️ **Configurable**: Easy configuration through JSON config file
- 🤖 **GitHub Actions Integration**: Fully automated workflow execution
- 📊 **Multiple Sources**: Support for multiple blog feed sources

## Quick Start

### 1. Configure Blog Feeds

Edit `mcp_config.json` to add your blog feed URLs:

```json
{
  "mcp_config": {
    "blog_feeds": [
      {
        "name": "Personal Blog",
        "url": "https://your-blog.com/feed.xml",
        "enabled": true
      }
    ]
  }
}
```

### 2. Manual Blog Post Addition

You can manually add blog posts using GitHub Actions:

1. Go to **Actions** tab in your repository
2. Select **MCP Blog Integration** workflow
3. Click **Run workflow**
4. Fill in:
   - **Blog post title**: Your post title
   - **Blog post URL**: Link to your post
   - **Blog post description**: (Optional) Brief description

### 3. Automatic Updates

The system automatically:
- Runs every 6 hours to check for new blog posts
- Updates the README.md file with latest posts
- Commits changes back to the repository

## Configuration

### mcp_config.json

```json
{
  "mcp_config": {
    "blog_feeds": [...],           // RSS/Atom feed URLs
    "update_schedule": "0 */6 * * *", // Cron schedule
    "max_posts": 5,                // Maximum posts to display
    "auto_commit": true,           // Auto-commit changes
    "commit_message_template": "..." // Commit message template
  }
}
```

### Environment Variables

No special environment variables required - uses default GitHub Actions tokens.

## Python Script Usage

You can also run the integration script locally:

```bash
# Install dependencies
pip install -r requirements.txt

# Update from feeds
python mcp_blog_integration.py --update

# Add custom post
python mcp_blog_integration.py --add "Post Title" "https://post-url.com" --description "Optional description"
```

## Workflow Files

### `.github/workflows/mcp-blog-integration.yml`
- Handles automated blog post updates
- Supports manual blog post addition
- Runs on schedule and workflow_dispatch

### `.github/workflows/stack-overflow-workflow.yml`
- Updates StackOverflow activity
- Modernized with latest Action versions

### `.github/workflows/snake.yml`
- Generates the GitHub contribution snake animation
- Updates daily

## Troubleshooting

### Common Issues

1. **No posts appearing**: Check if feed URLs are correct and accessible
2. **Workflow not running**: Verify the cron schedule and workflow permissions
3. **Commits not appearing**: Ensure the workflow has write permissions

### Debug Mode

To debug the Python script:

```bash
python -c "
from mcp_blog_integration import MCPBlogIntegration
integrator = MCPBlogIntegration()
posts = integrator.fetch_blog_posts()
print(f'Found {len(posts)} posts')
for post in posts:
    print(f'- {post[\"title\"]}')
"
```

## Contributing

Feel free to improve the MCP integration system:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the MIT License.