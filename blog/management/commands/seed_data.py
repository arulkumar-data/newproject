import os
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from blog.models import Category, Tag, Article, AffiliateProduct


class Command(BaseCommand):
    help = 'Seed the database with sample data for development'

    def handle(self, *args, **options):
        self.stdout.write('[*] Seeding database...')

        # Create superuser
        if not User.objects.filter(username='admin').exists():
            user = User.objects.create_superuser(
                username='admin',
                email='admin@techpulse.com',
                password='admin123',
                first_name='Sarah',
                last_name='Johnson'
            )
            self.stdout.write(self.style.SUCCESS('[+] Created admin user (admin / admin123)'))
        else:
            user = User.objects.get(username='admin')
            self.stdout.write('  Admin user already exists')

        # Create Categories
        categories_data = [
            {'name': 'Electronics', 'slug': 'electronics', 'description': 'Latest gadgets, smartphones, and electronic devices reviewed and compared.', 'icon': 'fas fa-laptop', 'order': 1},
            {'name': 'Home Appliances', 'slug': 'home-appliances', 'description': 'Smart home devices, kitchen appliances, and home improvement tech.', 'icon': 'fas fa-home', 'order': 2},
            {'name': 'Audio & Music', 'slug': 'audio-music', 'description': 'Headphones, speakers, and audio equipment reviews.', 'icon': 'fas fa-headphones', 'order': 3},
            {'name': 'Gaming', 'slug': 'gaming', 'description': 'Gaming consoles, accessories, and the latest game reviews.', 'icon': 'fas fa-gamepad', 'order': 4},
            {'name': 'Wearables', 'slug': 'wearables', 'description': 'Smartwatches, fitness trackers, and wearable technology.', 'icon': 'fas fa-clock', 'order': 5},
            {'name': 'Software & Apps', 'slug': 'software-apps', 'description': 'Software reviews, app recommendations, and productivity tools.', 'icon': 'fas fa-code', 'order': 6},
        ]

        categories = {}
        for cat_data in categories_data:
            cat, created = Category.objects.get_or_create(
                slug=cat_data['slug'],
                defaults=cat_data
            )
            categories[cat_data['slug']] = cat
            status = '[+] Created' if created else '    Exists'
            self.stdout.write(f'{status}: {cat.name}')

        # Create Tags
        tags_data = ['Best Picks', '2026', 'Budget', 'Premium', 'Wireless', 'Smart Home', 'AI Powered', 'Eco Friendly', 'Best Seller', 'Editor\'s Choice']
        tags = {}
        for tag_name in tags_data:
            tag, _ = Tag.objects.get_or_create(name=tag_name)
            tags[tag_name] = tag

        self.stdout.write(self.style.SUCCESS(f'[+] Created {len(tags)} tags'))

        # Create Articles
        articles_data = [
            {
                'title': 'The Best Smartphones of 2026: Our Top Picks for Every Budget',
                'slug': 'best-smartphones-2026',
                'category': 'electronics',
                'excerpt': 'We\'ve tested over 50 smartphones to bring you the definitive guide to the best phones you can buy in 2026, from budget-friendly options to premium flagships.',
                'content': '''<h2>Finding Your Perfect Smartphone</h2>
<p>The smartphone market in 2026 is more exciting than ever. With advances in AI-powered cameras, foldable displays, and battery technology, there's never been a better time to upgrade your device.</p>

<p>We've spent months testing the latest releases from Samsung, Apple, Google, and more to help you find the perfect phone.</p>

<h2>Best Overall: Samsung Galaxy S26 Ultra</h2>
<p>The Samsung Galaxy S26 Ultra is our top pick for 2026. With its stunning 6.9-inch LTPO AMOLED display, Snapdragon 8 Gen 5 processor, and revolutionary 200MP camera system with AI scene optimization, it sets the standard for what a flagship phone should be.</p>

<h3>Key Features</h3>
<ul>
<li>6.9" QHD+ LTPO AMOLED, 120Hz adaptive refresh</li>
<li>Snapdragon 8 Gen 5 processor</li>
<li>200MP main + 50MP ultrawide + 50MP telephoto camera</li>
<li>5,500mAh battery with 65W fast charging</li>
<li>Built-in S Pen with AI features</li>
</ul>

<blockquote>The S26 Ultra represents the pinnacle of smartphone engineering in 2026. Its AI capabilities are genuinely useful and not just marketing fluff.</blockquote>

<h2>Best Value: Google Pixel 10a</h2>
<p>Google continues to deliver incredible value with the Pixel 10a. At just $449, you get the same AI-powered camera processing as the flagship Pixel 10 Pro, making it the best camera phone for the price.</p>

<h2>Best for iOS Users: iPhone 17 Pro</h2>
<p>Apple's iPhone 17 Pro brings a complete redesign with a titanium frame, under-display Face ID, and the most powerful A19 Pro chip. The camera system now includes a 48MP ultrawide lens and improved computational photography.</p>

<h2>Best Foldable: Samsung Galaxy Z Fold 7</h2>
<p>The foldable category has matured significantly, and the Galaxy Z Fold 7 is the culmination of Samsung's years of innovation. The crease is virtually invisible, and the software optimization makes multitasking a breeze.</p>

<h2>Our Verdict</h2>
<p>No matter your budget or preferences, 2026 offers incredible smartphone options. We recommend starting with our top pick, the Samsung Galaxy S26 Ultra, but the Pixel 10a offers unbeatable value for those on a budget.</p>''',
                'is_featured': True,
                'is_trending': True,
                'tags': ['Best Picks', '2026', 'Premium'],
                'products': [
                    {'name': 'Samsung Galaxy S26 Ultra', 'price': '$1,299.99', 'original_price': '$1,399.99', 'rating': 4.8, 'affiliate_url': 'https://example.com/s26-ultra', 'description': 'Best overall smartphone with 200MP camera and S Pen.', 'cta_text': 'Check Price on Amazon'},
                    {'name': 'Google Pixel 10a', 'price': '$449.00', 'original_price': '$499.00', 'rating': 4.5, 'affiliate_url': 'https://example.com/pixel-10a', 'description': 'Best value smartphone with flagship-level camera.', 'cta_text': 'Buy Now'},
                ]
            },
            {
                'title': 'Top 10 Robot Vacuums That Actually Keep Your Home Spotless',
                'slug': 'top-robot-vacuums-2026',
                'category': 'home-appliances',
                'excerpt': 'After 200+ hours of testing, we\'ve found the robot vacuums that truly deliver on their promises. From pet hair to deep cleaning, here are our picks.',
                'content': '''<h2>Why Robot Vacuums Have Changed the Game</h2>
<p>Robot vacuums have evolved from novelty gadgets to essential home appliances. Modern models use LiDAR navigation, AI object recognition, and self-emptying bases to keep your floors spotless with minimal effort.</p>

<h2>Best Overall: iRobot Roomba j9+</h2>
<p>The Roomba j9+ combines powerful suction with intelligent object avoidance. Its PrecisionVision Navigation can identify and avoid pet waste, cables, and small objects with remarkable accuracy.</p>

<h3>What We Love</h3>
<ul>
<li>Advanced object recognition technology</li>
<li>Self-emptying Clean Base included</li>
<li>Excellent carpet and hard floor performance</li>
<li>Smart home integration with Alexa and Google Home</li>
</ul>

<h2>Best Budget: Roborock Q8 Max+</h2>
<p>The Roborock Q8 Max+ offers LiDAR navigation and strong suction at a fraction of the price of premium models. It's the best entry point into the robot vacuum world.</p>

<h2>Best for Pet Owners: Ecovacs Deebot X2 Omni</h2>
<p>If you have pets, the Deebot X2 Omni is your best friend. Its powerful suction and tangle-free brush roll handle pet hair with ease, and the hot water mop washing feature keeps things hygienic.</p>

<h2>Making the Right Choice</h2>
<p>Consider your home's layout, flooring type, and whether you have pets when choosing a robot vacuum. All our picks offer excellent app control and scheduling features.</p>''',
                'is_featured': True,
                'is_trending': True,
                'tags': ['Best Picks', '2026', 'Smart Home'],
                'products': [
                    {'name': 'iRobot Roomba j9+', 'price': '$799.00', 'original_price': '$899.00', 'rating': 4.7, 'affiliate_url': 'https://example.com/roomba-j9', 'description': 'Best overall robot vacuum with PrecisionVision Navigation.', 'cta_text': 'Check Price'},
                    {'name': 'Roborock Q8 Max+', 'price': '$399.00', 'original_price': '$449.00', 'rating': 4.4, 'affiliate_url': 'https://example.com/roborock-q8', 'description': 'Best budget robot vacuum with LiDAR navigation.', 'cta_text': 'Buy Now'},
                ]
            },
            {
                'title': 'Sony WH-1000XM6 Review: The Noise-Cancelling King Returns',
                'slug': 'sony-wh-1000xm6-review',
                'category': 'audio-music',
                'excerpt': 'Sony\'s latest flagship headphones push noise cancellation to new limits. We test whether the XM6 lives up to the hype and justifies its premium price tag.',
                'content': '''<h2>Setting the Standard, Again</h2>
<p>Sony's WH-1000XM series has been the gold standard for noise-cancelling headphones, and the XM6 continues that legacy with significant improvements across the board.</p>

<h2>Design & Comfort</h2>
<p>The XM6 features a refined design with softer ear cushions and a lighter frame. Sony has reduced the weight by 15% compared to the XM5, making these the most comfortable XM headphones yet. The carbon fiber headband provides excellent durability without added weight.</p>

<h2>Noise Cancellation</h2>
<p>Using a new Integrated Processor V3, the XM6 analyzes and blocks noise with unprecedented precision. In our testing, it eliminated 98% of ambient noise, outperforming every competitor we've tested.</p>

<h3>Sound Quality</h3>
<p>The 40mm drivers deliver rich, detailed audio with deep bass and crystal-clear highs. LDAC support ensures Hi-Res Audio streaming, and the new DSEE Extreme AI upscaling makes even compressed audio sound fantastic.</p>

<h2>Battery Life</h2>
<p>Sony claims 40 hours with ANC on, and our tests confirmed 38 hours of real-world use. A 3-minute quick charge provides 3 hours of playback — perfect for those last-minute trips.</p>

<h2>The Verdict</h2>
<p>The WH-1000XM6 is the best noise-cancelling headphone you can buy. Period. While the price is premium, the improvements in comfort, ANC, and sound quality justify every penny.</p>''',
                'is_featured': True,
                'is_trending': True,
                'tags': ['Premium', 'Editor\'s Choice'],
                'products': [
                    {'name': 'Sony WH-1000XM6', 'price': '$349.99', 'original_price': '$399.99', 'rating': 4.9, 'affiliate_url': 'https://example.com/sony-xm6', 'description': 'Industry-leading noise cancellation with 40-hour battery life.', 'cta_text': 'Check Best Price'},
                ]
            },
            {
                'title': 'PlayStation 6 vs Xbox Series Z: Which Next-Gen Console Should You Buy?',
                'slug': 'ps6-vs-xbox-series-z',
                'category': 'gaming',
                'excerpt': 'The next generation of gaming consoles is here. We compare the PS6 and Xbox Series Z in every way that matters to help you make the right choice.',
                'content': '''<h2>The Next Generation is Here</h2>
<p>Both Sony and Microsoft have launched their next-generation consoles, and both are impressive pieces of hardware. But which one deserves a spot under your TV?</p>

<h2>Hardware Comparison</h2>
<p>The PS6 features a custom AMD RDNA 5 GPU with 28 teraflops of computing power, while the Xbox Series Z pushes slightly ahead with 30 teraflops. Both consoles support 8K output and feature ultra-fast solid-state drives.</p>

<h2>Exclusive Games</h2>
<p>Sony's first-party lineup includes new entries in God of War, Horizon, and Spider-Man, along with exciting new IPs. Microsoft counters with Halo, Forza, and a growing library of Bethesda and Activision titles.</p>

<h2>Game Pass vs PlayStation Plus</h2>
<p>Xbox Game Pass remains the best value in gaming with day-one access to all first-party titles. PlayStation Plus has improved significantly but still doesn't match Game Pass's value proposition.</p>

<h2>Our Recommendation</h2>
<p>If exclusive games matter most to you, the PS6 is the way to go. If value and game library breadth are your priorities, the Xbox Series Z with Game Pass is unbeatable.</p>''',
                'is_featured': False,
                'is_trending': True,
                'tags': ['2026', 'Best Picks'],
                'products': [
                    {'name': 'PlayStation 6', 'price': '$499.99', 'original_price': '', 'rating': 4.7, 'affiliate_url': 'https://example.com/ps6', 'description': 'Next-gen console with stunning exclusives.', 'cta_text': 'Pre-Order Now'},
                    {'name': 'Xbox Series Z', 'price': '$499.99', 'original_price': '', 'rating': 4.6, 'affiliate_url': 'https://example.com/xbox-z', 'description': 'Powerful console with Game Pass included.', 'cta_text': 'Pre-Order Now'},
                ]
            },
            {
                'title': 'Apple Watch Ultra 3 Review: The Ultimate Adventure Smartwatch',
                'slug': 'apple-watch-ultra-3-review',
                'category': 'wearables',
                'excerpt': 'Apple\'s most rugged smartwatch gets satellite messaging, a brighter display, and advanced health sensors. Is it worth the premium price?',
                'content': '''<h2>Built for Adventure</h2>
<p>The Apple Watch Ultra 3 is designed for those who push their limits. Whether you're climbing mountains, diving into the ocean, or running ultramarathons, this watch is built to keep up.</p>

<h2>Design & Durability</h2>
<p>The 49mm titanium case is virtually indestructible. Apple has upgraded to a sapphire crystal display that's now 3000 nits bright — visible even in direct Saharan sunlight. The new customizable Action Button has been joined by a second programmable button for even more quick-access functions.</p>

<h2>Health & Fitness Features</h2>
<p>New in Ultra 3 are blood pressure monitoring, continuous blood glucose estimation, and an advanced body temperature sensor. These join the existing heart rate, ECG, and blood oxygen monitoring for a comprehensive health picture.</p>

<h2>Battery Life</h2>
<p>Apple claims 72 hours in normal mode and 120 hours in Low Power Mode. In our testing, we consistently got 60+ hours with always-on display and regular workout tracking — exceptional for a smartwatch this capable.</p>

<h2>The Verdict</h2>
<p>The Apple Watch Ultra 3 is expensive, but it's also the most capable smartwatch ever made. If you need a rugged companion for outdoor adventures that also excels in daily life, nothing else comes close.</p>''',
                'is_featured': True,
                'is_trending': False,
                'tags': ['Premium', 'Editor\'s Choice', '2026'],
                'products': [
                    {'name': 'Apple Watch Ultra 3', 'price': '$849.00', 'original_price': '$899.00', 'rating': 4.8, 'affiliate_url': 'https://example.com/aw-ultra-3', 'description': 'The most capable Apple Watch ever with advanced health sensors.', 'cta_text': 'Buy on Apple Store'},
                ]
            },
            {
                'title': '7 Must-Have Productivity Apps That Will Transform Your Workflow',
                'slug': 'must-have-productivity-apps-2026',
                'category': 'software-apps',
                'excerpt': 'Boost your productivity with these game-changing apps. From AI writing assistants to project management tools, here\'s what we recommend.',
                'content': '''<h2>Work Smarter, Not Harder</h2>
<p>The right tools can dramatically improve your productivity. We've tested dozens of apps to find the ones that actually make a difference in your daily workflow.</p>

<h2>1. Notion AI Pro</h2>
<p>Notion has evolved into an all-in-one workspace with powerful AI capabilities. The AI can draft documents, summarize meetings, manage projects, and even generate code snippets. It's the Swiss Army knife of productivity apps.</p>

<h2>2. Arc Browser</h2>
<p>Arc has revolutionized how we browse the web. With Spaces, Split Views, and built-in Boosts, it's designed for people who spend their workday in the browser.</p>

<h2>3. Raycast</h2>
<p>Raycast replaces Spotlight on Mac with a powerful launcher that can control your entire computer. From snippets to window management to AI chat, it's the productivity tool you didn't know you needed.</p>

<h2>4. Todoist</h2>
<p>Still the best task manager for most people. The natural language input and smart scheduling make it effortless to capture and organize tasks.</p>

<h2>5. Linear</h2>
<p>For software teams, Linear is the project management tool that actually feels good to use. Fast, beautiful, and thoughtfully designed.</p>

<h2>Start with One</h2>
<p>Don't try to adopt all these tools at once. Pick the one that addresses your biggest pain point and master it before adding more.</p>''',
                'is_featured': False,
                'is_trending': True,
                'tags': ['Best Picks', '2026', 'AI Powered'],
                'products': []
            },
            {
                'title': 'Best Air Purifiers for Allergies: Breathe Easy This Season',
                'slug': 'best-air-purifiers-allergies',
                'category': 'home-appliances',
                'excerpt': 'Combat allergens, dust, and pollutants with our top picks for air purifiers. Lab-tested and real-world approved for allergy sufferers.',
                'content': '''<h2>Clean Air Matters</h2>
<p>Indoor air quality significantly impacts your health, especially if you suffer from allergies. A good air purifier can remove 99.97% of airborne particles, including pollen, dust mites, pet dander, and mold spores.</p>

<h2>Best Overall: Dyson Purifier Big+Quiet Formaldehyde</h2>
<p>Dyson's latest air purifier is powerful enough for large rooms while remaining whisper-quiet. The HEPA H13 filter captures particles as small as 0.1 microns, and the catalytic filter continuously destroys formaldehyde.</p>

<h2>Best Budget: Levoit Core 400S</h2>
<p>The Levoit Core 400S offers impressive purification performance at a fraction of the price. Its VortexAir Technology and true HEPA filter make it an excellent choice for bedrooms and medium-sized rooms.</p>

<h2>Best Smart Features: Coway Airmega 400</h2>
<p>The Coway Airmega 400 features real-time air quality monitoring and auto-adjusts its fan speed accordingly. The dual HEPA filters can handle rooms up to 1,560 sq ft.</p>

<h2>Tips for Allergy Sufferers</h2>
<ul>
<li>Run your purifier 24/7 for best results</li>
<li>Replace filters on schedule</li>
<li>Place the unit in your bedroom for better sleep</li>
<li>Keep windows closed during high pollen days</li>
</ul>''',
                'is_featured': True,
                'is_trending': False,
                'tags': ['Best Picks', 'Budget', 'Eco Friendly'],
                'products': [
                    {'name': 'Dyson Purifier Big+Quiet', 'price': '$699.99', 'original_price': '$799.99', 'rating': 4.6, 'affiliate_url': 'https://example.com/dyson-purifier', 'description': 'Premium air purifier with formaldehyde destruction.', 'cta_text': 'Shop Dyson'},
                    {'name': 'Levoit Core 400S', 'price': '$179.99', 'original_price': '$219.99', 'rating': 4.5, 'affiliate_url': 'https://example.com/levoit-400s', 'description': 'Best budget HEPA air purifier with app control.', 'cta_text': 'Check Price'},
                ]
            },
            {
                'title': 'Wireless Earbuds Showdown: AirPods Pro 3 vs Galaxy Buds 4 Pro',
                'slug': 'airpods-pro-3-vs-galaxy-buds-4-pro',
                'category': 'audio-music',
                'excerpt': 'Two wireless earbud giants go head-to-head. We test sound quality, noise cancellation, comfort, and battery life to crown a winner.',
                'content': '''<h2>The Battle for Your Ears</h2>
<p>Apple and Samsung make the two most popular wireless earbuds on the market. The AirPods Pro 3 and Galaxy Buds 4 Pro both promise premium audio and active noise cancellation. But which pair should you choose?</p>

<h2>Sound Quality</h2>
<p>The Galaxy Buds 4 Pro edge ahead in raw audio quality with their new dual-driver design. Bass is deeper and more controlled, while highs are crisp without being harsh. The AirPods Pro 3 counter with Adaptive Audio, which automatically adjusts sound based on your environment.</p>

<h2>Noise Cancellation</h2>
<p>Apple takes the crown here. The AirPods Pro 3's noise cancellation is simply in a class of its own, blocking out more ambient noise than any competitor. The Galaxy Buds 4 Pro are excellent, but Apple's implementation is more consistent across different noise environments.</p>

<h2>Our Pick</h2>
<p>iPhone users should go with the AirPods Pro 3. Android users will find the Galaxy Buds 4 Pro to be the better choice. Both are excellent — you can't go wrong either way.</p>''',
                'is_featured': False,
                'is_trending': True,
                'tags': ['2026', 'Wireless', 'Premium'],
                'products': [
                    {'name': 'AirPods Pro 3', 'price': '$249.00', 'original_price': '$279.00', 'rating': 4.7, 'affiliate_url': 'https://example.com/airpods-pro-3', 'description': 'Best noise cancellation for iPhone users.', 'cta_text': 'Buy on Apple'},
                    {'name': 'Galaxy Buds 4 Pro', 'price': '$229.00', 'original_price': '$249.00', 'rating': 4.6, 'affiliate_url': 'https://example.com/galaxy-buds-4', 'description': 'Best sound quality for Android users.', 'cta_text': 'Check Price'},
                ]
            },
        ]

        for article_data in articles_data:
            if Article.objects.filter(slug=article_data['slug']).exists():
                self.stdout.write(f'  Exists: {article_data["title"][:50]}...')
                continue

            article = Article.objects.create(
                title=article_data['title'],
                slug=article_data['slug'],
                author=user,
                category=categories[article_data['category']],
                excerpt=article_data['excerpt'],
                content=article_data['content'],
                status='published',
                is_featured=article_data['is_featured'],
                is_trending=article_data['is_trending'],
            )

            for tag_name in article_data.get('tags', []):
                if tag_name in tags:
                    article.tags.add(tags[tag_name])

            for i, prod_data in enumerate(article_data.get('products', [])):
                AffiliateProduct.objects.create(
                    article=article,
                    name=prod_data['name'],
                    price=prod_data['price'],
                    original_price=prod_data.get('original_price', ''),
                    rating=prod_data.get('rating', 0),
                    affiliate_url=prod_data['affiliate_url'],
                    description=prod_data.get('description', ''),
                    cta_text=prod_data.get('cta_text', 'Check Price'),
                    position=i,
                )

            self.stdout.write(self.style.SUCCESS(f'[+] Created: {article.title[:50]}...'))

        self.stdout.write('')
        self.stdout.write(self.style.SUCCESS('[OK] Database seeded successfully!'))
        self.stdout.write(self.style.SUCCESS('     Admin login: admin / admin123'))
        self.stdout.write(self.style.SUCCESS('     Run: python manage.py runserver'))
