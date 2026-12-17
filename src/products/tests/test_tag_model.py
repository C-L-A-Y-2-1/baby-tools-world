from django.core.exceptions import ValidationError
from django.test import TestCase

from products.models import Category, Product, Tag


class TagTestCase(TestCase):

    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(
            name="Test Category",
            slug="test-category",
        )
        cls.product = Product.objects.create(
            name="Test Product",
            price="19.99",
            category=cls.category,
        )

    def test_tag_name_is_easy(self):
        tag = Tag(name="BPA-free")
        tag.full_clean()
        tag.save()

        self.assertEqual(tag.name, "BPA-free")
        self.assertEqual(Tag.objects.count(), 1)
        self.product.tags.add(tag)
        self.assertIn(tag, self.product.tags.all())
        self.assertIn(self.product, tag.products.all())

    def test_tag_without_name_fails(self):
        with self.assertRaises(ValidationError):
            tag = Tag(name="")
            tag.full_clean()

        self.assertEqual(Tag.objects.count(), 0)

    def test_duplicate_tag_name_fails(self):
        Tag.objects.create(name="BPA-free")

        with self.assertRaises(ValidationError):
            duplicate_tag = Tag(name="BPA-free")
            duplicate_tag.full_clean()

        self.assertEqual(Tag.objects.count(), 1)
