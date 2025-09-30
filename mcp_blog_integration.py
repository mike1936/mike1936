#!/usr/bin/env python3
"""
MCP Blog Post Integration Script

This script provides a mechanism to update blog posts through MCP (Model Context Protocol).
It fetches blog posts from various sources and updates the README.md file automatically.
"""

import os
import re
import requests
from datetime import datetime
from typing import List, Dict, Optional
import feedparser
import json


class MCPBlogIntegration:
    def __init__(self, readme_path: str = "README.md"):
        self.readme_path = readme_path
        self.blog_feeds = [
            # Add blog feed URLs here
            # "https://your-blog.com/feed.xml",
            # "https://medium.com/@yourusername/feed",
        ]
        
    def fetch_blog_posts(self, max_posts: int = 5) -> List[Dict]:
        """Fetch latest blog posts from configured feeds."""
        all_posts = []
        
        for feed_url in self.blog_feeds:
            try:
                feed = feedparser.parse(feed_url)
                for entry in feed.entries[:max_posts]:
                    post = {
                        'title': entry.title,
                        'link': entry.link,
                        'published': entry.get('published', ''),
                        'summary': entry.get('summary', ''),
                        'author': entry.get('author', 'Mike1936')
                    }
                    all_posts.append(post)
            except Exception as e:
                print(f"Error fetching from {feed_url}: {e}")
                
        # Sort by publication date and return most recent
        all_posts.sort(key=lambda x: x.get('published', ''), reverse=True)
        return all_posts[:max_posts]
    
    def format_blog_posts(self, posts: List[Dict]) -> str:
        """Format blog posts as markdown list."""
        if not posts:
            return "*No recent blog posts available*"
            
        formatted_posts = []
        for post in posts:
            # Format the post as a markdown link
            title = post['title']
            link = post['link']
            formatted_posts.append(f"- [{title}]({link})")
            
        return "\n".join(formatted_posts)
    
    def update_readme_blog_section(self, blog_content: str) -> bool:
        """Update the blog section in README.md."""
        try:
            with open(self.readme_path, 'r', encoding='utf-8') as file:
                content = file.read()
            
            # Define the pattern to match the MCP blog section
            pattern = r'(<!-- MCP-BLOG-START -->).*?(<!-- MCP-BLOG-END -->)'
            replacement = f'\\1\n{blog_content}\n\\2'
            
            # Update the content
            updated_content = re.sub(pattern, replacement, content, flags=re.DOTALL)
            
            # Write back to file
            with open(self.readme_path, 'w', encoding='utf-8') as file:
                file.write(updated_content)
                
            return True
            
        except Exception as e:
            print(f"Error updating README: {e}")
            return False
    
    def add_custom_blog_post(self, title: str, url: str, description: str = "") -> bool:
        """Add a custom blog post via MCP interface."""
        try:
            # Read current content
            with open(self.readme_path, 'r', encoding='utf-8') as file:
                content = file.read()
            
            # Extract current blog posts
            pattern = r'<!-- MCP-BLOG-START -->(.*?)<!-- MCP-BLOG-END -->'
            match = re.search(pattern, content, re.DOTALL)
            
            if match:
                current_blog_content = match.group(1).strip()
                
                # Add new post at the top
                new_post = f"- [{title}]({url})"
                if description:
                    new_post += f" - {description}"
                
                if current_blog_content and not current_blog_content.startswith("*No recent"):
                    new_content = f"{new_post}\n{current_blog_content}"
                else:
                    new_content = new_post
                
                # Limit to 5 most recent posts
                lines = new_content.split('\n')
                if len(lines) > 5:
                    lines = lines[:5]
                new_content = '\n'.join(lines)
                
                return self.update_readme_blog_section(new_content)
                
        except Exception as e:
            print(f"Error adding custom blog post: {e}")
            return False
    
    def run_update(self) -> bool:
        """Run the blog update process."""
        print("🔄 Fetching latest blog posts...")
        
        # Fetch from feeds
        posts = self.fetch_blog_posts()
        
        if posts:
            print(f"📝 Found {len(posts)} recent blog posts")
            blog_content = self.format_blog_posts(posts)
        else:
            print("ℹ️  No blog posts found, using placeholder")
            blog_content = "*No recent blog posts available*"
        
        # Update README
        success = self.update_readme_blog_section(blog_content)
        
        if success:
            print("✅ README.md updated successfully!")
            return True
        else:
            print("❌ Failed to update README.md")
            return False


def main():
    """Main function for CLI usage."""
    import argparse
    
    parser = argparse.ArgumentParser(description='MCP Blog Integration Tool')
    parser.add_argument('--update', action='store_true', help='Update blog posts from feeds')
    parser.add_argument('--add', nargs=2, metavar=('TITLE', 'URL'), help='Add custom blog post')
    parser.add_argument('--description', help='Description for custom blog post')
    parser.add_argument('--readme', default='README.md', help='Path to README.md file')
    
    args = parser.parse_args()
    
    integrator = MCPBlogIntegration(args.readme)
    
    if args.update:
        integrator.run_update()
    elif args.add:
        title, url = args.add
        description = args.description or ""
        success = integrator.add_custom_blog_post(title, url, description)
        if success:
            print(f"✅ Added blog post: {title}")
        else:
            print(f"❌ Failed to add blog post: {title}")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()