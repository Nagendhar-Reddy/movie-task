from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from apps.demo.models import Post, Comment
import random
from datetime import datetime, timedelta


class Command(BaseCommand):
    help = 'Create sample posts and comments for testing'
    
    def handle(self, *args, **options):
        # Create users if they don't exist
        users = []
        for i in range(5):
            user, created = User.objects.get_or_create(
                username=f'user{i+1}',
                defaults={'email': f'user{i+1}@example.com'}
            )
            users.append(user)
        
        # Create posts
        posts = []
        for i in range(20):
            post = Post.objects.create(
                text=f'This is post number {i+1}. Lorem ipsum dolor sit amet.',
                user=random.choice(users),
                timestamp=datetime.now() - timedelta(hours=random.randint(1, 100))
            )
            posts.append(post)
        
        # Create comments
        for post in posts:
            comment_count = random.randint(0, 8)
            for j in range(comment_count):
                Comment.objects.create(
                    text=f'Comment {j+1} on post {post.text[:20]}...',
                    post=post,
                    user=random.choice(users),
                    timestamp=post.timestamp + timedelta(minutes=random.randint(1, 120))
                )
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created {len(posts)} posts and comments'
            )
        )
