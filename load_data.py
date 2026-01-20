from store.models import Category, Product

# Create categories
electronics = Category.objects.create(name='Electronics', slug='electronics')
clothing = Category.objects.create(name='Clothing', slug='clothing')
books = Category.objects.create(name='Books', slug='books')

# Create products
Product.objects.create(
    category=electronics,
    name='Smartphone',
    slug='smartphone',
    description='Latest model smartphone with advanced features',
    price=699.99,
    stock=50
)

Product.objects.create(
    category=electronics,
    name='Laptop',
    slug='laptop',
    description='High-performance laptop for work and gaming',
    price=1299.99,
    stock=30
)

Product.objects.create(
    category=clothing,
    name='T-Shirt',
    slug='t-shirt',
    description='Comfortable cotton t-shirt',
    price=19.99,
    stock=100
)

Product.objects.create(
    category=books,
    name='Python Programming',
    slug='python-programming',
    description='Comprehensive guide to Python programming',
    price=39.99,
    stock=75
)

print("Sample data loaded successfully!")