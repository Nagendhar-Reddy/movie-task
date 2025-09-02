from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from .models import Post, Comment
import json


class PostAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        
        # Create test users
        self.user1 = User.objects.create_user(username='user1', email='user1@test.com')
        self.user2 = User.objects.create_user(username='user2', email='user2@test.com')
        
        # Create test posts
        self.post1 = Post.objects.create(text='First post', user=self.user1)
        self.post2 = Post.objects.create(text='Second post', user=self.user2)
        
        # Create test comments
        Comment.objects.create(text='Comment 1 on post 1', post=self.post1, user=self.user2)
        Comment.objects.create(text='Comment 2 on post 1', post=self.post1, user=self.user1)
        Comment.objects.create(text='Comment 1 on post 2', post=self.post2, user=self.user1)
    
    def test_post_list_endpoint(self):
        url = reverse('post-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        data = response.json()
        self.assertIn('results', data)
        self.assertIn('count', data)
        self.assertIn('next', data)
        self.assertIn('previous', data)
        
        # Check post structure
        posts = data['results']
        self.assertTrue(len(posts) > 0)
        
        post = posts[0]
        self.assertIn('id', post)
        self.assertIn('text', post)
        self.assertIn('timestamp', post)
        self.assertIn('user', post)
        self.assertIn('comment_count', post)
        self.assertIn('comments', post)
        
        # Check user structure
        self.assertIn('username', post['user'])
        
        # Check comments structure
        if post['comments']:
            comment = post['comments'][0]
            self.assertIn('id', comment)
            self.assertIn('text', comment)
            self.assertIn('timestamp', comment)
            self.assertIn('user', comment)
    
    def test_pagination(self):
        url = reverse('post-list')
        response = self.client.get(url, {'page_size': 1})
        
        data = response.json()
        self.assertEqual(len(data['results']), 1)
        self.assertIsNotNone(data.get('next'))
    
    def test_post_ordering(self):
        url = reverse('post-list')
        response = self.client.get(url)
        
        posts = response.json()['results']
        
        # Posts should be ordered by timestamp, latest first
        for i in range(len(posts) - 1):
            current_timestamp = posts[i]['timestamp']
            next_timestamp = posts[i + 1]['timestamp']
            self.assertGreaterEqual(current_timestamp, next_timestamp)

