"""apps/blog serializers."""
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Category, Tag, Post


class BlogCategorySerializer(serializers.ModelSerializer):
    post_count = serializers.SerializerMethodField()

    class Meta:
        model = Category
        fields = ['id', 'name', 'slug', 'description', 'post_count']

    def get_post_count(self, obj):
        return obj.posts.filter(status='published').count()


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name', 'slug']


class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'first_name', 'last_name']


class PostListSerializer(serializers.ModelSerializer):
    author = AuthorSerializer(read_only=True)
    category = BlogCategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Post
        fields = [
            'id', 'author', 'category', 'tags',
            'title', 'slug', 'excerpt', 'featured_img',
            'meta_title', 'meta_desc', 'status', 'is_featured',
            'views', 'published_at', 'created_at',
        ]


class PostDetailSerializer(PostListSerializer):
    class Meta(PostListSerializer.Meta):
        fields = PostListSerializer.Meta.fields + ['content', 'updated_at']


class PostWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = [
            'category', 'tags', 'title', 'slug', 'excerpt',
            'content', 'featured_img', 'meta_title', 'meta_desc',
            'status', 'is_featured', 'published_at',
        ]
