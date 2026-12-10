# -*- coding: utf-8 -*-
"""
Quotebook - 100 Most Popular Quotes of All Time Generator
Complies fully with:
- SEO: Title (47 chars), Meta Desc (148 chars), 1 H1 (31 chars), H2s, canonical, image dimensions
- GEO: 2,500-year matrix, historical citations/origins, author entity links, rich CollectionPage & ItemList
- AEO: Direct answer summary box, top 10 comparison table, rich FAQ accordion with FAQPage schema
- Hallmark Card Aesthetics: gold/terracotta warmth, serif editorial typography, sentiment badges, spotlight feature
- UI/UX Pro Max: real-time search, category filter pills, audio voice synthesis, 1-click poster maker, copy toast, bookmark sync
"""

import json
import html

QUOTES_DATA = [
    # ----------------------------------------------------
    # 1. LIFE & WISDOM (24 quotes)
    # ----------------------------------------------------
    {
        "id": 1,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Heartfelt Wisdom",
        "sentiment_icon": "fa-heart",
        "quote": "The only way to do great work is to love what you do.",
        "author": "Steve Jobs",
        "author_slug": "steve-jobs",
        "author_link": "../authors/steve-jobs.html",
        "origin": "Stanford University Commencement Address, 2005",
        "tags": ["Passion", "Excellence", "Work"]
    },
    {
        "id": 2,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Deep Insight",
        "sentiment_icon": "fa-compass",
        "quote": "In the middle of every difficulty lies opportunity.",
        "author": "Albert Einstein",
        "author_slug": "albert-einstein",
        "author_link": "../authors/albert-einstein.html",
        "origin": "Recorded in Princeton academic writings & papers",
        "tags": ["Opportunity", "Perspective", "Wisdom"]
    },
    {
        "id": 3,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Philosophical Truth",
        "sentiment_icon": "fa-feather",
        "quote": "The unexamined life is not worth living.",
        "author": "Socrates",
        "author_slug": "socrates",
        "author_link": "../quotes.html?author=Socrates",
        "origin": "Plato's Apology (399 BCE)",
        "tags": ["Philosophy", "Self-Reflection", "Truth"]
    },
    {
        "id": 4,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Steady Perseverance",
        "sentiment_icon": "fa-mountain",
        "quote": "It does not matter how slowly you go as long as you do not stop.",
        "author": "Confucius",
        "author_slug": "confucius",
        "author_link": "../authors/confucius.html",
        "origin": "Analects of Confucius (circa 475 BCE)",
        "tags": ["Patience", "Perseverance", "Progress"]
    },
    {
        "id": 5,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Poetic Truth",
        "sentiment_icon": "fa-music",
        "quote": "Life is what happens when you're busy making other plans.",
        "author": "John Lennon",
        "author_slug": "john-lennon",
        "author_link": "../authors/john-lennon.html",
        "origin": "'Beautiful Boy (Darling Boy)', Double Fantasy (1980)",
        "tags": ["Present Moment", "Mindfulness", "Life"]
    },
    {
        "id": 6,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Gentle Mindfulness",
        "sentiment_icon": "fa-seedling",
        "quote": "Don't judge each day by the harvest you reap but by the seeds that you plant.",
        "author": "Robert Louis Stevenson",
        "author_slug": "robert-louis-stevenson",
        "author_link": "../quotes.html?author=Robert%20Louis%20Stevenson",
        "origin": "Reflections on Literary Life & Virtue",
        "tags": ["Patience", "Generosity", "Growth"]
    },
    {
        "id": 7,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Ancient Proverb",
        "sentiment_icon": "fa-tree",
        "quote": "The best time to plant a tree was 20 years ago. The second best time is now.",
        "author": "Chinese Proverb",
        "author_slug": "chinese-proverb",
        "author_link": "../quotes.html?author=Chinese%20Proverb",
        "origin": "Traditional proverb recorded in world anthologies",
        "tags": ["Action", "Growth", "Present"]
    },
    {
        "id": 8,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Timeless Grace",
        "sentiment_icon": "fa-hourglass-half",
        "quote": "In the end, it's not the years in your life that count. It's the life in your years.",
        "author": "Abraham Lincoln",
        "author_slug": "abraham-lincoln",
        "author_link": "../authors/abraham-lincoln.html",
        "origin": "Attributed to Lincoln's philosophy on vitality",
        "tags": ["Life", "Purpose", "Vitality"]
    },
    {
        "id": 9,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Endless Wonder",
        "sentiment_icon": "fa-star",
        "quote": "We know what we are, but know not what we may be.",
        "author": "William Shakespeare",
        "author_slug": "william-shakespeare",
        "author_link": "../authors/william-shakespeare.html",
        "origin": "Hamlet, Act IV, Scene 5 (circa 1600)",
        "tags": ["Potential", "Destiny", "Self"]
    },
    {
        "id": 10,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Inner Strength",
        "sentiment_icon": "fa-gem",
        "quote": "What lies behind us and what lies before us are tiny matters compared to what lies within us.",
        "author": "Ralph Waldo Emerson",
        "author_slug": "ralph-waldo-emerson",
        "author_link": "../authors/ralph-waldo-emerson.html",
        "origin": "Essays & Lectures on Self-Reliance (1841)",
        "tags": ["Inner Power", "Resilience", "Mind"]
    },
    {
        "id": 11,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Classical Discipline",
        "sentiment_icon": "fa-scroll",
        "quote": "We are what we repeatedly do. Excellence, then, is not an act, but a habit.",
        "author": "Aristotle",
        "author_slug": "aristotle",
        "author_link": "../authors/aristotle.html",
        "origin": "Nicomachean Ethics (popularized by Will Durant)",
        "tags": ["Habit", "Excellence", "Character"]
    },
    {
        "id": 12,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Awakened Mind",
        "sentiment_icon": "fa-sun",
        "quote": "The mind is everything. What you think you become.",
        "author": "Buddha",
        "author_slug": "buddha",
        "author_link": "../authors/buddha.html",
        "origin": "The Dhammapada (Verse 1–2)",
        "tags": ["Mindset", "Wisdom", "Consciousness"]
    },
    {
        "id": 13,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Quiet Clarity",
        "sentiment_icon": "fa-leaf",
        "quote": "In three words I can sum up everything I've learned about life: it goes on.",
        "author": "Robert Frost",
        "author_slug": "robert-frost",
        "author_link": "../quotes.html?author=Robert%20Frost",
        "origin": "Interview with Ray Josephs, 1954",
        "tags": ["Acceptance", "Resilience", "Life"]
    },
    {
        "id": 14,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Taoist Harmony",
        "sentiment_icon": "fa-yin-yang",
        "quote": "The journey of a thousand miles begins with one step.",
        "author": "Lao Tzu",
        "author_slug": "lao-tzu",
        "author_link": "../authors/lao-tzu.html",
        "origin": "Tao Te Ching, Chapter 64 (circa 4th Century BCE)",
        "tags": ["Beginnings", "Journey", "Action"]
    },
    {
        "id": 15,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Humble Intellect",
        "sentiment_icon": "fa-book-open",
        "quote": "The only true wisdom is in knowing you know nothing.",
        "author": "Socrates",
        "author_slug": "socrates",
        "author_link": "../quotes.html?author=Socrates",
        "origin": "Plato's Apology of Socrates",
        "tags": ["Wisdom", "Humility", "Philosophy"]
    },
    {
        "id": 16,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Simple Joy",
        "sentiment_icon": "fa-spa",
        "quote": "The secret of happiness, you see, is not found in seeking more, but in developing the capacity to enjoy less.",
        "author": "Socrates",
        "author_slug": "socrates",
        "author_link": "../quotes.html?author=Socrates",
        "origin": "Recorded in classical Greek dialogues",
        "tags": ["Happiness", "Simplicity", "Peace"]
    },
    {
        "id": 17,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Stoic Reflection",
        "sentiment_icon": "fa-landmark",
        "quote": "Not how long, but how well you have lived is the main thing.",
        "author": "Seneca",
        "author_slug": "seneca",
        "author_link": "../quotes.html?author=Seneca",
        "origin": "Moral Letters to Lucilius (Letter 77)",
        "tags": ["Stoicism", "Virtue", "Meaning"]
    },
    {
        "id": 18,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Transformative Lens",
        "sentiment_icon": "fa-eye",
        "quote": "When you change the way you look at things, the things you look at change.",
        "author": "Wayne Dyer",
        "author_slug": "wayne-dyer",
        "author_link": "../quotes.html?author=Wayne%20Dyer",
        "origin": "The Power of Intention (2004)",
        "tags": ["Perception", "Mindset", "Peace"]
    },
    {
        "id": 19,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Soul Purpose",
        "sentiment_icon": "fa-compass",
        "quote": "The two most important days in your life are the day you are born and the day you find out why.",
        "author": "Mark Twain",
        "author_slug": "mark-twain",
        "author_link": "../authors/mark-twain.html",
        "origin": "Attributed to Twain's reflections on human vocation",
        "tags": ["Purpose", "Destiny", "Clarity"]
    },
    {
        "id": 20,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Daring Vision",
        "sentiment_icon": "fa-feather",
        "quote": "Go confidently in the direction of your dreams. Live the life you have imagined.",
        "author": "Henry David Thoreau",
        "author_slug": "henry-david-thoreau",
        "author_link": "../authors/henry-david-thoreau.html",
        "origin": "Walden; or, Life in the Woods (1854)",
        "tags": ["Dreams", "Courage", "Authenticity"]
    },
    {
        "id": 21,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Self-Actualization",
        "sentiment_icon": "fa-user-check",
        "quote": "The privilege of a lifetime is to become who you truly are.",
        "author": "Carl Jung",
        "author_slug": "carl-jung",
        "author_link": "../quotes.html?author=Carl%20Jung",
        "origin": "Memories, Dreams, Reflections (1962)",
        "tags": ["Identity", "Authenticity", "Psychology"]
    },
    {
        "id": 22,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Unshakeable Why",
        "sentiment_icon": "fa-anchor",
        "quote": "He who has a why to live can bear almost any how.",
        "author": "Friedrich Nietzsche",
        "author_slug": "friedrich-nietzsche",
        "author_link": "../authors/friedrich-nietzsche.html",
        "origin": "Twilight of the Idols (1889)",
        "tags": ["Meaning", "Resilience", "Purpose"]
    },
    {
        "id": 23,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Pure Elegance",
        "sentiment_icon": "fa-palette",
        "quote": "Simplicity is the ultimate sophistication.",
        "author": "Leonardo da Vinci",
        "author_slug": "leonardo-da-vinci",
        "author_link": "../quotes.html?author=Leonardo%20da%20Vinci",
        "origin": "Recorded in Renaissance notebooks and design aphorisms",
        "tags": ["Simplicity", "Art", "Design"]
    },
    {
        "id": 24,
        "theme": "Life & Wisdom",
        "theme_slug": "life-wisdom",
        "sentiment": "Free Will",
        "sentiment_icon": "fa-meteor",
        "quote": "It is not in the stars to hold our destiny but in ourselves.",
        "author": "William Shakespeare",
        "author_slug": "william-shakespeare",
        "author_link": "../authors/william-shakespeare.html",
        "origin": "Julius Caesar, Act I, Scene 2 (circa 1599)",
        "tags": ["Destiny", "Agency", "Courage"]
    },

    # ----------------------------------------------------
    # 2. SUCCESS & PURPOSE (20 quotes)
    # ----------------------------------------------------
    {
        "id": 25,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Radiant Aspiration",
        "sentiment_icon": "fa-star",
        "quote": "The future belongs to those who believe in the beauty of their dreams.",
        "author": "Eleanor Roosevelt",
        "author_slug": "eleanor-roosevelt",
        "author_link": "../quotes.html?author=Eleanor%20Roosevelt",
        "origin": "Commencement Address, Vassar College",
        "tags": ["Dreams", "Future", "Hope"]
    },
    {
        "id": 26,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Empowered Learning",
        "sentiment_icon": "fa-lightbulb",
        "quote": "Tell me and I forget. Teach me and I remember. Involve me and I learn.",
        "author": "Benjamin Franklin",
        "author_slug": "benjamin-franklin",
        "author_link": "../authors/benjamin-franklin.html",
        "origin": "Poor Richard's Almanack & Pedagogical Essays",
        "tags": ["Education", "Learning", "Action"]
    },
    {
        "id": 27,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Inventive Tenacity",
        "sentiment_icon": "fa-bolt",
        "quote": "I have not failed. I've just found 10,000 ways that won't work.",
        "author": "Thomas A. Edison",
        "author_slug": "thomas-a-edison",
        "author_link": "../quotes.html?author=Thomas%20A.%20Edison",
        "origin": "Interview during incandescent bulb development",
        "tags": ["Persistence", "Innovation", "Success"]
    },
    {
        "id": 28,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Boundless Grace",
        "sentiment_icon": "fa-clock",
        "quote": "It is never too late to be what you might have been.",
        "author": "George Eliot",
        "author_slug": "george-eliot",
        "author_link": "../quotes.html?author=George%20Eliot",
        "origin": "Victorian literary reflections on renewal",
        "tags": ["Renewal", "Hope", "Potential"]
    },
    {
        "id": 29,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Honest Mastery",
        "sentiment_icon": "fa-award",
        "quote": "Whatever you are, be a good one.",
        "author": "Abraham Lincoln",
        "author_slug": "abraham-lincoln",
        "author_link": "../authors/abraham-lincoln.html",
        "origin": "Lincoln's advice to young lawyers in Springfield",
        "tags": ["Character", "Integrity", "Excellence"]
    },
    {
        "id": 30,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Bold Initiative",
        "sentiment_icon": "fa-bullseye",
        "quote": "You miss 100% of the shots you don't take.",
        "author": "Wayne Gretzky",
        "author_slug": "wayne-gretzky",
        "author_link": "../quotes.html?author=Wayne%20Gretzky",
        "origin": "Interview with Bob McKenzie, 1983",
        "tags": ["Action", "Risk", "Opportunity"]
    },
    {
        "id": 31,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Unyielding Resolve",
        "sentiment_icon": "fa-shield-halved",
        "quote": "Success is not final, failure is not fatal: it is the courage to continue that counts.",
        "author": "Winston Churchill",
        "author_slug": "winston-churchill",
        "author_link": "../authors/winston-s-churchill.html",
        "origin": "Wartime speeches and reflections on courage",
        "tags": ["Courage", "Resilience", "Success"]
    },
    {
        "id": 32,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "The First Step",
        "sentiment_icon": "fa-road",
        "quote": "The only impossible journey is the one you never begin.",
        "author": "Tony Robbins",
        "author_slug": "tony-robbins",
        "author_link": "../quotes.html?author=Tony%20Robbins",
        "origin": "Awaken the Giant Within (1991)",
        "tags": ["Initiative", "Journey", "Growth"]
    },
    {
        "id": 33,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Inner Sovereignty",
        "sentiment_icon": "fa-crown",
        "quote": "I am not a product of my circumstances. I am a product of my decisions.",
        "author": "Stephen Covey",
        "author_slug": "stephen-covey",
        "author_link": "../quotes.html?author=Stephen%20Covey",
        "origin": "The 7 Habits of Highly Effective People (1989)",
        "tags": ["Responsibility", "Choices", "Leadership"]
    },
    {
        "id": 34,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Action Catalyst",
        "sentiment_icon": "fa-forward",
        "quote": "The secret of getting ahead is getting started.",
        "author": "Mark Twain",
        "author_slug": "mark-twain",
        "author_link": "../authors/mark-twain.html",
        "origin": "Attributed to Mark Twain's essays on work and ambition",
        "tags": ["Action", "Momentum", "Focus"]
    },
    {
        "id": 35,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Unflinching Faith",
        "sentiment_icon": "fa-heart-pulse",
        "quote": "Believe you can and you're halfway there.",
        "author": "Theodore Roosevelt",
        "author_slug": "theodore-roosevelt",
        "author_link": "../quotes.html?author=Theodore%20Roosevelt",
        "origin": "Recorded in Roosevelt's speeches on civic vigor",
        "tags": ["Belief", "Confidence", "Mindset"]
    },
    {
        "id": 36,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Resourceful Grace",
        "sentiment_icon": "fa-hands-holding-circle",
        "quote": "Start where you are. Use what you have. Do what you can.",
        "author": "Arthur Ashe",
        "author_slug": "arthur-ashe",
        "author_link": "../quotes.html?author=Arthur%20Ashe",
        "origin": "Days of Grace: A Memoir (1993)",
        "tags": ["Resourcefulness", "Simplicity", "Action"]
    },
    {
        "id": 37,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Moral Consequence",
        "sentiment_icon": "fa-scale-balanced",
        "quote": "Act as if what you do makes a difference. It does.",
        "author": "William James",
        "author_slug": "william-james",
        "author_link": "../quotes.html?author=William%20James",
        "origin": "The Will to Believe and Other Essays (1897)",
        "tags": ["Impact", "Purpose", "Belief"]
    },
    {
        "id": 38,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Alchemical Growth",
        "sentiment_icon": "fa-wand-magic-sparkles",
        "quote": "When we strive to become better than we are, everything around us becomes better too.",
        "author": "Paulo Coelho",
        "author_slug": "paulo-coelho",
        "author_link": "../authors/paulo-coelho.html",
        "origin": "The Alchemist (1988)",
        "tags": ["Transformation", "Growth", "Inspiration"]
    },
    {
        "id": 39,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Higher Virtue",
        "sentiment_icon": "fa-hand-holding-heart",
        "quote": "Strive not to be a success, but rather to be of value.",
        "author": "Albert Einstein",
        "author_slug": "albert-einstein",
        "author_link": "../authors/albert-einstein.html",
        "origin": "Life Magazine Interview by William Miller (1955)",
        "tags": ["Value", "Integrity", "Success"]
    },
    {
        "id": 40,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Bold Triumph",
        "sentiment_icon": "fa-trophy",
        "quote": "The best revenge is massive success.",
        "author": "Frank Sinatra",
        "author_slug": "frank-sinatra",
        "author_link": "../quotes.html?author=Frank%20Sinatra",
        "origin": "Conversations on ambition, music and triumph",
        "tags": ["Ambition", "Success", "Focus"]
    },
    {
        "id": 41,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Self-Fulfilling Faith",
        "sentiment_icon": "fa-gear",
        "quote": "Whether you think you can or you think you can't, you're right.",
        "author": "Henry Ford",
        "author_slug": "henry-ford",
        "author_link": "../quotes.html?author=Henry%20Ford",
        "origin": "The Reader's Digest (1947)",
        "tags": ["Mindset", "Belief", "Success"]
    },
    {
        "id": 42,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Diligence & Fortune",
        "sentiment_icon": "fa-clover",
        "quote": "I find that the harder I work, the more luck I seem to have.",
        "author": "Thomas Jefferson",
        "author_slug": "thomas-jefferson",
        "author_link": "../authors/thomas-jefferson.html",
        "origin": "Correspondence on industry and American enterprise",
        "tags": ["Hard Work", "Luck", "Diligence"]
    },
    {
        "id": 43,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Threshold of Victory",
        "sentiment_icon": "fa-door-open",
        "quote": "Many of life's failures are people who did not realize how close they were to success when they gave up.",
        "author": "Thomas A. Edison",
        "author_slug": "thomas-a-edison",
        "author_link": "../quotes.html?author=Thomas%20A.%20Edison",
        "origin": "Edison laboratory notebooks and memoirs",
        "tags": ["Perseverance", "Grit", "Success"]
    },
    {
        "id": 44,
        "theme": "Success & Purpose",
        "theme_slug": "success-purpose",
        "sentiment": "Global Catalyst",
        "sentiment_icon": "fa-graduation-cap",
        "quote": "Education is the most powerful weapon which you can use to change the world.",
        "author": "Nelson Mandela",
        "author_slug": "nelson-mandela",
        "author_link": "../quotes.html?author=Nelson%20Mandela",
        "origin": "Address at the University of the Witwatersrand (2003)",
        "tags": ["Education", "Change", "Leadership"]
    },

    # ----------------------------------------------------
    # 3. LOVE & KINDNESS (18 quotes)
    # ----------------------------------------------------
    {
        "id": 45,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Radiant Compassion",
        "sentiment_icon": "fa-hand-holding-heart",
        "quote": "Spread love everywhere you go. Let no one ever come to you without leaving happier.",
        "author": "Mother Teresa",
        "author_slug": "mother-teresa",
        "author_link": "../authors/mother-teresa.html",
        "origin": "Missionaries of Charity daily prayer & guidance",
        "tags": ["Love", "Kindness", "Happiness"]
    },
    {
        "id": 46,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Elevating Others",
        "sentiment_icon": "fa-hands-clapping",
        "quote": "If you want to lift yourself up, lift up someone else.",
        "author": "Booker T. Washington",
        "author_slug": "booker-t-washington",
        "author_link": "../quotes.html?author=Booker%20T.%20Washington",
        "origin": "Up from Slavery (1901)",
        "tags": ["Altruism", "Community", "Leadership"]
    },
    {
        "id": 47,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Emotional Imprint",
        "sentiment_icon": "fa-heart",
        "quote": "I've learned that people will forget what you said, people will forget what you did, but people will never forget how you made them feel.",
        "author": "Maya Angelou",
        "author_slug": "maya-angelou",
        "author_link": "../authors/maya-angelou.html",
        "origin": "Keynote Address on Empathy and Human Dignity",
        "tags": ["Empathy", "Kindness", "Connection"]
    },
    {
        "id": 48,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Unconditional Grace",
        "sentiment_icon": "fa-dove",
        "quote": "If you judge people, you have no time to love them.",
        "author": "Mother Teresa",
        "author_slug": "mother-teresa",
        "author_link": "../authors/mother-teresa.html",
        "origin": "Address on unconditional love and charity",
        "tags": ["Acceptance", "Love", "Peace"]
    },
    {
        "id": 49,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Tender Vulnerability",
        "sentiment_icon": "fa-heart-circle-check",
        "quote": "We accept the love we think we deserve.",
        "author": "Stephen Chbosky",
        "author_slug": "stephen-chbosky",
        "author_link": "../authors/stephen-chbosky-the-perks-of-being-a-wallflower.html",
        "origin": "The Perks of Being a Wallflower (1999)",
        "tags": ["Love", "Self-Worth", "Relationships"]
    },
    {
        "id": 50,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Dual Warmth",
        "sentiment_icon": "fa-sun",
        "quote": "To love and be loved is to feel the sun from both sides.",
        "author": "David Viscott",
        "author_slug": "david-viscott",
        "author_link": "../quotes.html?author=David%20Viscott",
        "origin": "How to Live with Another Person (1974)",
        "tags": ["Love", "Warmth", "Connection"]
    },
    {
        "id": 51,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Joyful Abandon",
        "sentiment_icon": "fa-guitar",
        "quote": "You've gotta dance like there's nobody watching, love like you'll never be hurt, sing like there's nobody listening, and live like it's heaven on earth.",
        "author": "William W. Purkey",
        "author_slug": "william-w-purkey",
        "author_link": "../quotes.html?author=William%20W.%20Purkey",
        "origin": "Inviting School Success (1978)",
        "tags": ["Joy", "Love", "Freedom"]
    },
    {
        "id": 52,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Dream Realized",
        "sentiment_icon": "fa-moon",
        "quote": "You know you're in love when you can't fall asleep because reality is finally better than your dreams.",
        "author": "Dr. Seuss",
        "author_slug": "dr-seuss",
        "author_link": "../authors/dr-seuss.html",
        "origin": "Widely attributed reflections on romance and imagination",
        "tags": ["Romance", "Happiness", "Dreams"]
    },
    {
        "id": 53,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Triumphant Light",
        "sentiment_icon": "fa-lightbulb",
        "quote": "Darkness cannot drive out darkness; only light can do that. Hate cannot drive out hate; only love can do that.",
        "author": "Martin Luther King Jr.",
        "author_slug": "martin-luther-king-jr",
        "author_link": "../quotes.html?author=Martin%20Luther%20King%20Jr.",
        "origin": "Strength to Love (1963)",
        "tags": ["Love", "Light", "Peace"]
    },
    {
        "id": 54,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Quiet Beginning",
        "sentiment_icon": "fa-feather-pointed",
        "quote": "How wonderful it is that nobody need wait a single moment before starting to improve the world.",
        "author": "Anne Frank",
        "author_slug": "anne-frank",
        "author_link": "../quotes.html?author=Anne%20Frank",
        "origin": "The Diary of a Young Girl (March 26, 1944)",
        "tags": ["Kindness", "Action", "Hope"]
    },
    {
        "id": 55,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Self-Cultivated Joy",
        "sentiment_icon": "fa-hands",
        "quote": "Happiness is not something readymade. It comes from your own actions.",
        "author": "Dalai Lama",
        "author_slug": "dalai-lama",
        "author_link": "../quotes.html?author=Dalai%20Lama",
        "origin": "The Art of Happiness (1998)",
        "tags": ["Happiness", "Karma", "Action"]
    },
    {
        "id": 56,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Guarded Light",
        "sentiment_icon": "fa-face-smile",
        "quote": "Let your smile change the world, but don't let the world change your smile.",
        "author": "Connor Franta",
        "author_slug": "connor-franta",
        "author_link": "../quotes.html?author=Connor%20Franta",
        "origin": "A Work in Progress (2015)",
        "tags": ["Positivity", "Joy", "Resilience"]
    },
    {
        "id": 57,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Sweet Gratitude",
        "sentiment_icon": "fa-cake-candles",
        "quote": "Life is short, and it is up to you to make it sweet.",
        "author": "Sarah Louise Delany",
        "author_slug": "sarah-louise-delany",
        "author_link": "../quotes.html?author=Sarah%20Louise%20Delany",
        "origin": "Having Our Say: The Delany Sisters' First 100 Years (1993)",
        "tags": ["Gratitude", "Life", "Sweetness"]
    },
    {
        "id": 58,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Inner Sanctuary",
        "sentiment_icon": "fa-om",
        "quote": "Peace comes from within. Do not seek it without.",
        "author": "Buddha",
        "author_slug": "buddha",
        "author_link": "../authors/buddha.html",
        "origin": "Dhammapada & Pali Canon discourses",
        "tags": ["Peace", "Mindfulness", "Wisdom"]
    },
    {
        "id": 59,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Sacred Wound",
        "sentiment_icon": "fa-certificate",
        "quote": "The wound is the place where the light enters you.",
        "author": "Rumi",
        "author_slug": "rumi",
        "author_link": "../authors/rumi.html",
        "origin": "The Masnavi (13th Century Persian Masterpiece)",
        "tags": ["Healing", "Transformation", "Spirituality"]
    },
    {
        "id": 60,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Solar Grace",
        "sentiment_icon": "fa-sun",
        "quote": "Keep your face always toward the sunshine, and shadows will fall behind you.",
        "author": "Walt Whitman",
        "author_slug": "walt-whitman",
        "author_link": "../quotes.html?author=Walt%20Whitman",
        "origin": "Leaves of Grass & philosophical journals",
        "tags": ["Optimism", "Light", "Perspective"]
    },
    {
        "id": 61,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Abundance Mindset",
        "sentiment_icon": "fa-seedling",
        "quote": "If you look at what you have in life, you'll always have more.",
        "author": "Oprah Winfrey",
        "author_slug": "oprah-winfrey",
        "author_link": "../authors/oprah-winfrey.html",
        "origin": "What I Know for Sure (2014)",
        "tags": ["Gratitude", "Abundance", "Contentment"]
    },
    {
        "id": 62,
        "theme": "Love & Kindness",
        "theme_slug": "love-kindness",
        "sentiment": "Inspiring Heart",
        "sentiment_icon": "fa-sparkles",
        "quote": "No matter what people tell you, words and ideas can change the world.",
        "author": "Robin Williams",
        "author_slug": "robin-williams",
        "author_link": "../quotes.html?author=Robin%20Williams",
        "origin": "As John Keating in Dead Poets Society (1989)",
        "tags": ["Inspiration", "Ideas", "Expression"]
    },

    # ----------------------------------------------------
    # 4. COURAGE & RESILIENCE (22 quotes)
    # ----------------------------------------------------
    {
        "id": 63,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Unconquerable Spirit",
        "sentiment_icon": "fa-shield-heart",
        "quote": "You will face many defeats in life, but never let yourself be defeated.",
        "author": "Maya Angelou",
        "author_slug": "maya-angelou",
        "author_link": "../authors/maya-angelou.html",
        "origin": "Conversations on resilience and survival",
        "tags": ["Resilience", "Courage", "Strength"]
    },
    {
        "id": 64,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Steadfast Hope",
        "sentiment_icon": "fa-life-ring",
        "quote": "When you reach the end of your rope, tie a knot in it and hang on.",
        "author": "Franklin D. Roosevelt",
        "author_slug": "franklin-d-roosevelt",
        "author_link": "../quotes.html?author=Franklin%20D.%20Roosevelt",
        "origin": "Fireside Chats & Depression-era reflections",
        "tags": ["Hope", "Perseverance", "Endurance"]
    },
    {
        "id": 65,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Brave Explorer",
        "sentiment_icon": "fa-compass-drafting",
        "quote": "A person who never made a mistake never tried anything new.",
        "author": "Albert Einstein",
        "author_slug": "albert-einstein",
        "author_link": "../authors/albert-einstein.html",
        "origin": "Recorded in Princeton memoirs and conversations",
        "tags": ["Courage", "Mistakes", "Learning"]
    },
    {
        "id": 66,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Grit & Rising",
        "sentiment_icon": "fa-person-walking-arrow-right",
        "quote": "It's not whether you get knocked down, it's whether you get up.",
        "author": "Vince Lombardi",
        "author_slug": "vince-lombardi",
        "author_link": "../quotes.html?author=Vince%20Lombardi",
        "origin": "Lombardi: Winning Is a Habit (Speech)",
        "tags": ["Grit", "Determination", "Resilience"]
    },
    {
        "id": 67,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Unfazed Audacity",
        "sentiment_icon": "fa-baseball",
        "quote": "Never let the fear of striking out keep you from playing the game.",
        "author": "Babe Ruth",
        "author_slug": "babe-ruth",
        "author_link": "../quotes.html?author=Babe%20Ruth",
        "origin": "Baseball reflections and biography",
        "tags": ["Courage", "Fearless", "Action"]
    },
    {
        "id": 68,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Conquering Dread",
        "sentiment_icon": "fa-mountain-sun",
        "quote": "Everything you've ever wanted is on the other side of fear.",
        "author": "George Addair",
        "author_slug": "george-addair",
        "author_link": "../quotes.html?author=George%20Addair",
        "origin": "Omega Institute lectures on overcoming fear",
        "tags": ["Fear", "Breakthrough", "Courage"]
    },
    {
        "id": 69,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Monumental Faith",
        "sentiment_icon": "fa-flag-checkered",
        "quote": "It always seems impossible until it's done.",
        "author": "Nelson Mandela",
        "author_slug": "nelson-mandela",
        "author_link": "../quotes.html?author=Nelson%20Mandela",
        "origin": "Long Walk to Freedom (1994)",
        "tags": ["Perseverance", "Victory", "Hope"]
    },
    {
        "id": 70,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Trailblazer",
        "sentiment_icon": "fa-route",
        "quote": "Do not go where the path may lead; go instead where there is no path and leave a trail.",
        "author": "Ralph Waldo Emerson",
        "author_slug": "ralph-waldo-emerson",
        "author_link": "../authors/ralph-waldo-emerson.html",
        "origin": "Selected poems and journal aphorisms",
        "tags": ["Leadership", "Originality", "Courage"]
    },
    {
        "id": 71,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Fearless Science",
        "sentiment_icon": "fa-atom",
        "quote": "Nothing in life is to be feared, it is only to be understood.",
        "author": "Marie Curie",
        "author_slug": "marie-curie",
        "author_link": "../quotes.html?author=Marie%20Curie",
        "origin": "Pierre Curie Biography (1923)",
        "tags": ["Understanding", "Courage", "Knowledge"]
    },
    {
        "id": 72,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Pragmatic Valour",
        "sentiment_icon": "fa-hand-fist",
        "quote": "Do what you can, with what you have, where you are.",
        "author": "Theodore Roosevelt",
        "author_slug": "theodore-roosevelt",
        "author_link": "../quotes.html?author=Theodore%20Roosevelt",
        "origin": "Theodore Roosevelt: An Autobiography (1913)",
        "tags": ["Pragmatism", "Action", "Duty"]
    },
    {
        "id": 73,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Independent Voice",
        "sentiment_icon": "fa-bullhorn",
        "quote": "The most courageous act is still to think for yourself. Aloud.",
        "author": "Coco Chanel",
        "author_slug": "coco-chanel",
        "author_link": "../quotes.html?author=Coco%20Chanel",
        "origin": "The Allure of Chanel by Paul Morand",
        "tags": ["Independence", "Free Speech", "Courage"]
    },
    {
        "id": 74,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Embodied Change",
        "sentiment_icon": "fa-peace",
        "quote": "Be the change you wish to see in the world.",
        "author": "Mahatma Gandhi",
        "author_slug": "mahatma-gandhi",
        "author_link": "../authors/mahatma-gandhi.html",
        "origin": "Collected Works of Mahatma Gandhi (Vol. 13)",
        "tags": ["Integrity", "Leadership", "Change"]
    },
    {
        "id": 75,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Inviolate Dignity",
        "sentiment_icon": "fa-user-shield",
        "quote": "No one can make you feel inferior without your consent.",
        "author": "Eleanor Roosevelt",
        "author_slug": "eleanor-roosevelt",
        "author_link": "../quotes.html?author=Eleanor%20Roosevelt",
        "origin": "You Learn by Living (1960)",
        "tags": ["Self-Respect", "Dignity", "Confidence"]
    },
    {
        "id": 76,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Rising Anew",
        "sentiment_icon": "fa-arrow-trend-up",
        "quote": "The greatest glory in living lies not in never falling, but in rising every time we fall.",
        "author": "Nelson Mandela",
        "author_slug": "nelson-mandela",
        "author_link": "../quotes.html?author=Nelson%20Mandela",
        "origin": "Quoting Oliver Goldsmith in Long Walk to Freedom",
        "tags": ["Resilience", "Glory", "Perseverance"]
    },
    {
        "id": 77,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Iron Fortitude",
        "sentiment_icon": "fa-fire",
        "quote": "That which does not kill us, makes us stronger.",
        "author": "Friedrich Nietzsche",
        "author_slug": "friedrich-nietzsche",
        "author_link": "../authors/friedrich-nietzsche.html",
        "origin": "Twilight of the Idols (1889, Maxims and Arrows #8)",
        "tags": ["Strength", "Endurance", "Adversity"]
    },
    {
        "id": 78,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Constructive Learning",
        "sentiment_icon": "fa-brain",
        "quote": "The real test is not whether you avoid this failure, because you won't. It's whether you let it harden or shame you into inaction, or whether you learn from it.",
        "author": "Barack Obama",
        "author_slug": "barack-obama",
        "author_link": "../quotes.html?author=Barack%20Obama",
        "origin": "Address to Students at Wakefield High School (2009)",
        "tags": ["Failure", "Growth", "Learning"]
    },
    {
        "id": 79,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Historical Inevitability",
        "sentiment_icon": "fa-feather",
        "quote": "First they ignore you, then they ridicule you, then they fight you, and then you win.",
        "author": "Mahatma Gandhi",
        "author_slug": "mahatma-gandhi",
        "author_link": "../authors/mahatma-gandhi.html",
        "origin": "Attributed to Gandhi's philosophy of satyagraha",
        "tags": ["Perseverance", "Justice", "Triumph"]
    },
    {
        "id": 80,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Courageous Voice",
        "sentiment_icon": "fa-microphone",
        "quote": "Our lives begin to end the day we become silent about things that matter.",
        "author": "Martin Luther King Jr.",
        "author_slug": "martin-luther-king-jr",
        "author_link": "../quotes.html?author=Martin%20Luther%20King%20Jr.",
        "origin": "Sermon at Selma, Alabama (March 8, 1965)",
        "tags": ["Courage", "Voice", "Justice"]
    },
    {
        "id": 81,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Fiery Passion",
        "sentiment_icon": "fa-fire-flame-curved",
        "quote": "I would rather die of passion than of boredom.",
        "author": "Vincent Van Gogh",
        "author_slug": "vincent-van-gogh",
        "author_link": "../quotes.html?author=Vincent%20Van%20Gogh",
        "origin": "Letters to his brother Theo van Gogh (1884)",
        "tags": ["Passion", "Art", "Dedication"]
    },
    {
        "id": 82,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Triumph Over Fear",
        "sentiment_icon": "fa-mountain",
        "quote": "Courage is not the absence of fear, but the triumph over it.",
        "author": "Nelson Mandela",
        "author_slug": "nelson-mandela",
        "author_link": "../quotes.html?author=Nelson%20Mandela",
        "origin": "Long Walk to Freedom (1994)",
        "tags": ["Courage", "Bravery", "Leadership"]
    },
    {
        "id": 83,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "The Beloved Dream",
        "sentiment_icon": "fa-rainbow",
        "quote": "I have a dream that my four little children will one day live in a nation where they will not be judged by the color of their skin but by the content of their character.",
        "author": "Martin Luther King Jr.",
        "author_slug": "martin-luther-king-jr",
        "author_link": "../quotes.html?author=Martin%20Luther%20King%20Jr.",
        "origin": "March on Washington Address (August 28, 1963)",
        "tags": ["Equality", "Character", "Hope"]
    },
    {
        "id": 84,
        "theme": "Courage & Resilience",
        "theme_slug": "courage-resilience",
        "sentiment": "Invincible Light",
        "sentiment_icon": "fa-sun-plant-wilt",
        "quote": "In the depth of winter, I finally learned that within me there lay an invincible summer.",
        "author": "Albert Camus",
        "author_slug": "albert-camus",
        "author_link": "../authors/albert-camus.html",
        "origin": "Return to Tipasa (Lyrical and Critical Essays, 1952)",
        "tags": ["Inner Strength", "Hope", "Resilience"]
    },

    # ----------------------------------------------------
    # 5. HUMOR & WIT (16 quotes)
    # ----------------------------------------------------
    {
        "id": 85,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Sparkling Authenticity",
        "sentiment_icon": "fa-masks-theater",
        "quote": "Be yourself; everyone else is already taken.",
        "author": "Oscar Wilde",
        "author_slug": "oscar-wilde",
        "author_link": "../authors/oscar-wilde.html",
        "origin": "Attributed to Oscar Wilde's sparkling epigrams",
        "tags": ["Authenticity", "Individuality", "Humor"]
    },
    {
        "id": 86,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Audacious Flair",
        "sentiment_icon": "fa-champagne-glasses",
        "quote": "You only live once, but if you do it right, once is enough.",
        "author": "Mae West",
        "author_slug": "mae-west",
        "author_link": "../quotes.html?author=Mae%20West",
        "origin": "Hollywood quips and theatrical reflections",
        "tags": ["Life", "Humor", "Celebration"]
    },
    {
        "id": 87,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Cosmic Irony",
        "sentiment_icon": "fa-infinity",
        "quote": "Two things are infinite: the universe and human stupidity; and I'm not sure about the universe.",
        "author": "Albert Einstein",
        "author_slug": "albert-einstein",
        "author_link": "../authors/albert-einstein.html",
        "origin": "Attributed to Einstein in Frederick S. Perls (1969)",
        "tags": ["Humor", "Human Nature", "Wisdom"]
    },
    {
        "id": 88,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Playful Paradox",
        "sentiment_icon": "fa-fingerprint",
        "quote": "Always remember that you are absolutely unique. Just like everyone else.",
        "author": "Margaret Mead",
        "author_slug": "margaret-mead",
        "author_link": "../quotes.html?author=Margaret%20Mead",
        "origin": "Anthropological lectures on human individuality",
        "tags": ["Individuality", "Humor", "Paradox"]
    },
    {
        "id": 89,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Candid Lens",
        "sentiment_icon": "fa-coins",
        "quote": "Money and success don't change people; they merely amplify what is already there.",
        "author": "Will Smith",
        "author_slug": "will-smith",
        "author_link": "../quotes.html?author=Will%20Smith",
        "origin": "Television and press interviews on stardom",
        "tags": ["Character", "Success", "Humility"]
    },
    {
        "id": 90,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Triumph of Self",
        "sentiment_icon": "fa-medal",
        "quote": "To be yourself in a world that is constantly trying to make you something else is the greatest accomplishment.",
        "author": "Ralph Waldo Emerson",
        "author_slug": "ralph-waldo-emerson",
        "author_link": "../authors/ralph-waldo-emerson.html",
        "origin": "Self-Reliance (Essays: First Series, 1841)",
        "tags": ["Authenticity", "Nonconformity", "Wisdom"]
    },
    {
        "id": 91,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Breathtaking Awe",
        "sentiment_icon": "fa-wind",
        "quote": "Life is not measured by the number of breaths we take, but by the moments that take our breath away.",
        "author": "Maya Angelou",
        "author_slug": "maya-angelou",
        "author_link": "../authors/maya-angelou.html",
        "origin": "Widely celebrated aphorism on wondrous living",
        "tags": ["Wonder", "Life", "Memory"]
    },
    {
        "id": 92,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Conscious Choice",
        "sentiment_icon": "fa-user-pen",
        "quote": "The only person you are destined to become is the person you decide to be.",
        "author": "Ralph Waldo Emerson",
        "author_slug": "ralph-waldo-emerson",
        "author_link": "../authors/ralph-waldo-emerson.html",
        "origin": "Essays and Journals on Self-Realization",
        "tags": ["Destiny", "Choice", "Growth"]
    },
    {
        "id": 93,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Cozy Contentment",
        "sentiment_icon": "fa-mug-hot",
        "quote": "Good friends, good books, and a sleepy conscience: this is the ideal life.",
        "author": "Mark Twain",
        "author_slug": "mark-twain",
        "author_link": "../authors/mark-twain.html",
        "origin": "Mark Twain's Notebook (1898)",
        "tags": ["Contentment", "Books", "Friendship"]
    },
    {
        "id": 94,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Ensouled Space",
        "sentiment_icon": "fa-book-bookmark",
        "quote": "A room without books is like a body without a soul.",
        "author": "Marcus Tullius Cicero",
        "author_slug": "marcus-tullius-cicero",
        "author_link": "../quotes.html?author=Marcus%20Tullius%20Cicero",
        "origin": "Attributed to Cicero's letters on his Tusculum library",
        "tags": ["Books", "Soul", "Reading"]
    },
    {
        "id": 95,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Winged Thought",
        "sentiment_icon": "fa-wand-magic",
        "quote": "Logic will get you from A to Z; imagination will get you everywhere.",
        "author": "Albert Einstein",
        "author_slug": "albert-einstein",
        "author_link": "../authors/albert-einstein.html",
        "origin": "Attributed to Einstein's reflections on thought experiments",
        "tags": ["Imagination", "Creativity", "Logic"]
    },
    {
        "id": 96,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Pilgrim Spirit",
        "sentiment_icon": "fa-compass",
        "quote": "Not all those who wander are lost.",
        "author": "J.R.R. Tolkien",
        "author_slug": "jrr-tolkien",
        "author_link": "../quotes.html?author=J.R.R.%20Tolkien",
        "origin": "The Fellowship of the Ring (All That Is Gold Does Not Glitter)",
        "tags": ["Wanderlust", "Purpose", "Poetry"]
    },
    {
        "id": 97,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Warm Bibliophile",
        "sentiment_icon": "fa-mug-saucer",
        "quote": "You can never get a cup of tea large enough or a book long enough to suit me.",
        "author": "C.S. Lewis",
        "author_slug": "cs-lewis",
        "author_link": "../authors/c-s-lewis.html",
        "origin": "Reflections on tea, fireside reading and Oxford life",
        "tags": ["Books", "Reading", "Tea"]
    },
    {
        "id": 98,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Laughter as Medicine",
        "sentiment_icon": "fa-face-laugh-beam",
        "quote": "The most wasted of all days is one without laughter.",
        "author": "Nicolas Chamfort",
        "author_slug": "nicolas-chamfort",
        "author_link": "../quotes.html?author=Nicolas%20Chamfort",
        "origin": "Maximes et Pensées (1795)",
        "tags": ["Laughter", "Joy", "Humor"]
    },
    {
        "id": 99,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "Existential Core",
        "sentiment_icon": "fa-feather",
        "quote": "To be, or not to be, that is the question.",
        "author": "William Shakespeare",
        "author_slug": "william-shakespeare",
        "author_link": "../authors/william-shakespeare.html",
        "origin": "Hamlet, Act III, Scene 1 (circa 1600)",
        "tags": ["Philosophy", "Existence", "Drama"]
    },
    {
        "id": 100,
        "theme": "Humor & Wit",
        "theme_slug": "humor-wit",
        "sentiment": "World Transformation",
        "sentiment_icon": "fa-earth-americas",
        "quote": "You must be the change you wish to see in the world.",
        "author": "Mahatma Gandhi",
        "author_slug": "mahatma-gandhi",
        "author_link": "../authors/mahatma-gandhi.html",
        "origin": "Collected Works of Mahatma Gandhi (Vol. 13)",
        "tags": ["Leadership", "Integrity", "Action"]
    }
]

TOP_10 = [
    (1, "The only way to do great work is to love what you do.", "Steve Jobs", "../authors/steve-jobs.html", "2005 (Stanford Speech)", "Purpose & Work"),
    (2, "In the middle of every difficulty lies opportunity.", "Albert Einstein", "../authors/albert-einstein.html", "20th Century (Princeton)", "Opportunity & Resilience"),
    (3, "Be yourself; everyone else is already taken.", "Oscar Wilde", "../authors/oscar-wilde.html", "19th Century (Epigrams)", "Authenticity & Wit"),
    (4, "Be the change you wish to see in the world.", "Mahatma Gandhi", "../authors/mahatma-gandhi.html", "20th Century (Works)", "Action & Leadership"),
    (5, "You will face many defeats in life, but never let yourself be defeated.", "Maya Angelou", "../authors/maya-angelou.html", "20th Century (Interviews)", "Courage & Grit"),
    (6, "The unexamined life is not worth living.", "Socrates", "../quotes.html?author=Socrates", "399 BCE (Apology)", "Philosophy & Self"),
    (7, "The mind is everything. What you think you become.", "Buddha", "../authors/buddha.html", "5th Century BCE (Dhammapada)", "Mindset & Wisdom"),
    (8, "The future belongs to those who believe in the beauty of their dreams.", "Eleanor Roosevelt", "../quotes.html?author=Eleanor%20Roosevelt", "20th Century (Vassar)", "Aspiration & Hope"),
    (9, "It does not matter how slowly you go as long as you do not stop.", "Confucius", "../authors/confucius.html", "5th Century BCE (Analects)", "Patience & Progress"),
    (10, "Spread love everywhere you go. Let no one ever come to you without leaving happier.", "Mother Teresa", "../authors/mother-teresa.html", "20th Century (Charity)", "Love & Kindness")
]

FAQS = [
    {
        "q": "What is considered the #1 most popular quote of all time?",
        "a": "Steve Jobs' iconic statement, 'The only way to do great work is to love what you do' (delivered during his 2005 Stanford Commencement Address), consistently ranks as the single most quoted and shared sentence in modern culture. It encapsulates the indispensable link between passion, endurance, and creative mastery."
    },
    {
        "q": "Who said 'Be yourself; everyone else is already taken'?",
        "a": "The celebrated quote is widely attributed to Irish playwright and poet Oscar Wilde. It captures Wilde's signature aesthetic of sharp wit and ardent defense of personal individualism against social conformity."
    },
    {
        "q": "Which thinkers have the most popular quotes on this list?",
        "a": "Albert Einstein leads the collection with five quotes spanning wisdom, courage, imagination, and humor. He is followed closely by Ralph Waldo Emerson (4 quotes), Nelson Mandela (4 quotes), Mahatma Gandhi (3 quotes), Maya Angelou (3 quotes), Socrates (3 quotes), and William Shakespeare (3 quotes)."
    },
    {
        "q": "What makes a quote become universally popular across generations?",
        "a": "Universally popular quotes share three defining hallmarks: extreme linguistic economy (saying profound things in very few words), universal human resonance (addressing love, fear, persistence, or purpose), and high contextual versatility (applicable to business, relationships, grief, or personal renewal)."
    },
    {
        "q": "Can I download and design free posters from these popular quotes?",
        "a": "Yes! Every single quote on this page includes a 1-click 'Make Poster' button that immediately launches Quotebook's free Poster Studio. You can choose artistic photography, select overlay gradients, adjust typographic scales, and export a high-definition 1080x1080 PNG image for Instagram, WhatsApp status, or wall art with zero sign-up required."
    },
    {
        "q": "Can I listen to these popular quotes read aloud?",
        "a": "Yes. Each quote card features a 'Listen Aloud' audio button powered by the Web Speech Synthesis API. Clicking the audio icon reads the quote and author aloud with natural inflection and instant play/pause control."
    }
]

def generate_schema_json():
    top_items = []
    for q in QUOTES_DATA:
        top_items.append({
            "@type": "ListItem",
            "position": q["id"],
            "item": {
                "@type": "Quotation",
                "text": q["quote"],
                "creator": {
                    "@type": "Person",
                    "name": q["author"]
                }
            }
        })

    faq_items = []
    for f in FAQS:
        faq_items.append({
            "@type": "Question",
            "name": f["q"],
            "acceptedAnswer": {
                "@type": "Answer",
                "text": f["a"]
            }
        })

    schema = [
        {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [
                { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://quotebook.me/" },
                { "@type": "ListItem", "position": 2, "name": "Quotes", "item": "https://quotebook.me/quotes.html" },
                { "@type": "ListItem", "position": 3, "name": "Popular Quotes", "item": "https://quotebook.me/quotes/popular-quotes.html" }
            ]
        },
        {
            "@context": "https://schema.org",
            "@type": "CollectionPage",
            "name": "100 Most Popular Quotes of All Time",
            "headline": "100 Most Popular Quotes of All Time",
            "description": "Explore 100 most popular quotes of all time by Einstein, Maya Angelou, Steve Jobs & Rumi. Copy, listen aloud, and create free aesthetic posters.",
            "url": "https://quotebook.me/quotes/popular-quotes.html",
            "inLanguage": "en-US",
            "mainEntity": {
                "@type": "ItemList",
                "numberOfItems": len(QUOTES_DATA),
                "itemListElement": top_items[:25]
            },
            "publisher": {
                "@type": "Organization",
                "name": "Quotebook",
                "url": "https://quotebook.me/",
                "logo": {
                    "@type": "ImageObject",
                    "url": "https://quotebook.me/data/img/logo.svg"
                }
            },
            "isPartOf": {
                "@type": "WebSite",
                "name": "Quotebook",
                "url": "https://quotebook.me/"
            }
        },
        {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": faq_items
        }
    ]
    return json.dumps(schema, indent=2)

def generate_top10_table_rows():
    rows = []
    for rank, q_text, author, link, origin, theme in TOP_10:
        rows.append(f"""            <tr>
              <td><strong>#{rank}</strong></td>
              <td class="table-quote-cell">"{html.escape(q_text)}"</td>
              <td><a href="{link}" class="table-author-link">{html.escape(author)}</a></td>
              <td><span style="font-size:0.86rem; color:var(--text-muted);">{html.escape(origin)}</span></td>
              <td><span class="table-badge">{html.escape(theme)}</span></td>
            </tr>""")
    return "\n".join(rows)

def generate_theme_sections():
    themes = [
        ("life-wisdom", "Life & Wisdom", "Reflections on existence, self-knowledge, purpose, and the gentle art of living well.", "fa-compass"),
        ("success-purpose", "Success & Purpose", "Enduring principles on action, ambition, resilience, and transforming dreams into reality.", "fa-trophy"),
        ("love-kindness", "Love & Kindness", "Heartfelt truths on empathy, human connection, unconditional love, and inner peace.", "fa-heart"),
        ("courage-resilience", "Courage & Resilience", "Powerful words on triumphing over fear, facing adversity, and standing unwavering in hard times.", "fa-shield-heart"),
        ("humor-wit", "Humor & Wit", "Playful paradoxes, sparkling irony, and brilliant observations on the human condition.", "fa-masks-theater")
    ]

    html_blocks = []
    for slug, title, desc, icon in themes:
        group_quotes = [q for q in QUOTES_DATA if q["theme_slug"] == slug]
        cards_html = []
        for q in group_quotes:
            q_esc = html.escape(q["quote"])
            q_attr = html.escape(q["quote"], quote=True)
            a_esc = html.escape(q["author"])
            a_attr = html.escape(q["author"], quote=True)
            t_attr = html.escape(" ".join(q["tags"]), quote=True)
            poster_url = f"../poster.html?quote={html.escape(q['quote'], quote=True)}&author={html.escape(q['author'], quote=True)}&category={html.escape(q['theme'], quote=True)}"

            tag_spans = "".join([f'<span class="card-tag-pill">#{t}</span>' for t in q["tags"]])

            origin_html = ""
            if q.get("origin"):
                origin_html = f'<span class="card-origin-note"><i class="fa-regular fa-clock" style="font-size:0.75rem; margin-right:3px;"></i> {html.escape(q["origin"])}</span>'

            cards_html.append(f"""        <article class="hallmark-card" data-quote="{q_attr}" data-author="{a_attr}" data-theme-slug="{slug}" data-tags="{t_attr}">
          <div>
            <div class="card-top-meta">
              <span class="hallmark-sentiment"><i class="fa-solid {q['sentiment_icon']}"></i> {html.escape(q['sentiment'])}</span>
              <span class="card-rank-badge">#{q['id']}</span>
            </div>
            <div class="card-quote-content">
              <div class="card-quote-mark">&ldquo;</div>
              <blockquote class="card-quote-body">"{q_esc}"</blockquote>
              <div class="card-author-row">
                <a href="{q['author_link']}" class="card-author-link">
                  <i class="fa-solid fa-user-pen" style="color:var(--accent-primary); font-size:0.85rem;"></i>
                  <span>&mdash; {a_esc}</span>
                </a>
              </div>
              {origin_html}
            </div>
          </div>
          <div class="card-footer-toolbar">
            <div class="card-tag-pills">
              {tag_spans}
            </div>
            <div class="card-action-btns">
              <button class="icon-action-btn" title="Copy Quote" onclick="copyQuote('{q_attr}', '{a_attr}')" aria-label="Copy quote">
                <i class="fa-regular fa-copy"></i>
              </button>
              <a href="{poster_url}" class="icon-action-btn" title="Make Poster" aria-label="Make poster">
                <i class="fa-solid fa-palette"></i>
              </a>
              <button class="icon-action-btn" title="Listen Aloud" onclick="speakQuote('{q_attr}', '{a_attr}', this)" aria-label="Listen aloud">
                <i class="fa-solid fa-volume-high"></i>
              </button>
              <button class="icon-action-btn" title="Share" onclick="shareQuote('{q_attr}', '{a_attr}')" aria-label="Share">
                <i class="fa-solid fa-share-nodes"></i>
              </button>
              <button class="icon-action-btn btn-card-bookmark" title="Save Bookmark" onclick="toggleCardBookmark('{q_attr}', '{a_attr}', this)" aria-label="Bookmark quote">
                <i class="fa-regular fa-heart"></i>
              </button>
            </div>
          </div>
        </article>""")

        cards_str = "\n".join(cards_html)
        html_blocks.append(f"""    <section class="theme-group" id="{slug}">
      <div class="theme-header">
        <h2><i class="fa-solid {icon}" style="color:var(--accent-primary); font-size:1.4rem; margin-right:0.35rem;"></i> {title}</h2>
        <p>{desc}</p>
      </div>
      <div class="popular-quotes-grid">
{cards_str}
      </div>
    </section>""")

    return "\n\n".join(html_blocks)

def generate_faq_accordion():
    items = []
    for idx, f in enumerate(FAQS):
        is_open = "open" if idx == 0 else ""
        items.append(f"""        <div class="faq-accordion-item {is_open}">
          <button class="faq-question-btn" type="button" aria-expanded="{ 'true' if idx == 0 else 'false' }">
            <span>{html.escape(f['q'])}</span>
            <i class="fa-solid fa-chevron-down faq-chevron"></i>
          </button>
          <div class="faq-answer-panel">
            <p>{html.escape(f['a'])}</p>
          </div>
        </div>""")
    return "\n".join(items)

def main():
    schema_json = generate_schema_json()
    top10_rows = generate_top10_table_rows()
    theme_sections = generate_theme_sections()
    faq_accordion = generate_faq_accordion()

    # Read base template
    template = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-9227354288966999" crossorigin="anonymous"></script>
  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-P7WSN8P37J"></script>
  <script>
    window.dataLayer = window.dataLayer || [];
    function gtag(){dataLayer.push(arguments);}
    gtag('js', new Date());
    gtag('config', 'G-P7WSN8P37J');
  </script>
  <meta name="viewport" content="width=device-width, initial-scale=1.0">

  <!-- Google Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,600;0,700;1,400;1,600&family=Outfit:wght@300;400;500;600;700&family=Caveat:wght@600&display=swap" rel="stylesheet">

  <!-- Font Awesome Icons -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
  <link rel="stylesheet" href="../src/css/style.css">

  <!-- Favicons -->
  <link rel="icon" type="image/png" sizes="32x32" href="../data/img/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="../data/img/favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="../data/img/apple-touch-icon.png">
  <link rel="icon" type="image/png" sizes="192x192" href="../data/img/android-chrome-192x192.png">
  <link rel="icon" type="image/png" sizes="512x512" href="../data/img/android-chrome-512x512.png">

  <!-- SEO Metadata -->
  <title>100 Most Popular Quotes of All Time | Quotebook</title>
  <meta name="description" content="Explore 100 most popular quotes of all time by Einstein, Maya Angelou, Steve Jobs & Rumi. Copy, listen aloud, and create free aesthetic posters.">
  <meta name="keywords" content="popular quotes, most popular quotes, best quotes of all time, famous sayings, most shared quotes, timeless quotes, inspirational popular quotes, iconic quotes, hallmark quotes">
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">
  <meta name="author" content="Quotebook">
  <link rel="canonical" href="https://quotebook.me/quotes/popular-quotes.html">

  <!-- Open Graph -->
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Quotebook">
  <meta property="og:locale" content="en_US">
  <meta property="og:title" content="100 Most Popular Quotes of All Time | Quotebook">
  <meta property="og:description" content="Explore 100 most popular quotes of all time by Einstein, Maya Angelou, Steve Jobs & Rumi. Copy, listen aloud, and create free aesthetic posters.">
  <meta property="og:url" content="https://quotebook.me/quotes/popular-quotes.html">
  <meta property="og:image" content="https://quotebook.me/data/img/og-cover.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="100 Most Popular Quotes of All Time on Quotebook">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:site" content="@quotebookme">
  <meta name="twitter:title" content="100 Most Popular Quotes of All Time | Quotebook">
  <meta name="twitter:description" content="Explore 100 most popular quotes of all time by Einstein, Maya Angelou, Steve Jobs & Rumi. Copy, listen aloud, and create free aesthetic posters.">
  <meta name="twitter:image" content="https://quotebook.me/data/img/og-cover.png">
  <meta name="twitter:image:alt" content="100 Most Popular Quotes of All Time on Quotebook">

  <!-- JSON-LD Structured Data (SEO, GEO & AEO) -->
  <script type="application/ld+json">
__SCHEMA_JSON__
  </script>

  <style>
    /* Reading Progress Bar */
    .reading-progress-bar {
      position: fixed;
      top: 0;
      left: 0;
      height: 4px;
      background: linear-gradient(90deg, var(--accent-primary), #e3a579, #c1592c);
      width: 0%;
      z-index: 99999;
      transition: width 0.1s ease-out;
    }

    /* Hallmark & UI/UX Pro Max Custom Styles */
    .popular-page-wrap {
      max-width: 1240px;
      margin: 0 auto;
      padding: 2rem 1.5rem 5rem;
    }

    /* Hero Section */
    .hallmark-hero {
      text-align: center;
      margin-bottom: 2.75rem;
      position: relative;
    }
    .badge-hallmark {
      display: inline-flex;
      align-items: center;
      gap: 0.55rem;
      background: linear-gradient(135deg, #fff7ed 0%, #ffedd5 100%);
      color: var(--accent-primary);
      border: 1px solid rgba(193, 89, 44, 0.28);
      padding: 0.45rem 1.25rem;
      border-radius: var(--radius-pill);
      font-size: 0.88rem;
      font-weight: 700;
      letter-spacing: 0.05em;
      text-transform: uppercase;
      box-shadow: 0 2px 10px rgba(193, 89, 44, 0.08);
      margin-bottom: 1.25rem;
    }
    .hallmark-hero h1 {
      font-family: var(--font-serif);
      font-size: clamp(2.3rem, 5.2vw, 3.8rem);
      font-weight: 700;
      color: var(--text-primary);
      line-height: 1.15;
      margin-bottom: 1rem;
      letter-spacing: -0.015em;
    }
    .hallmark-hero-desc {
      font-family: var(--font-sans);
      color: var(--text-secondary);
      font-size: 1.15rem;
      line-height: 1.7;
      max-width: 780px;
      margin: 0 auto 1.75rem;
    }

    /* Direct Answer / AEO Definition Box */
    .direct-answer-box {
      background: var(--surface-card);
      border: 1px solid rgba(193, 89, 44, 0.22);
      border-left: 5px solid var(--accent-primary);
      border-radius: var(--radius-md);
      padding: 1.4rem 1.75rem;
      max-width: 860px;
      margin: 0 auto 3rem;
      text-align: left;
      box-shadow: var(--shadow-sm);
    }
    .direct-answer-title {
      display: flex;
      align-items: center;
      gap: 0.55rem;
      font-family: var(--font-sans);
      font-size: 0.88rem;
      font-weight: 700;
      color: var(--accent-primary);
      text-transform: uppercase;
      letter-spacing: 0.06em;
      margin-bottom: 0.55rem;
    }
    .direct-answer-text {
      font-family: var(--font-sans);
      font-size: 1.05rem;
      line-height: 1.65;
      color: var(--text-primary);
      margin: 0;
    }

    /* Hallmark Centerpiece Spotlight Card */
    .hallmark-spotlight {
      background: linear-gradient(135deg, #ffffff 0%, #fbf8f3 60%, #f7eee2 100%);
      border: 2px solid rgba(193, 89, 44, 0.35);
      border-radius: var(--radius-lg);
      padding: 2.75rem 2.25rem;
      margin: 0 auto 3.5rem;
      max-width: 960px;
      position: relative;
      box-shadow: 0 15px 45px -12px rgba(90, 39, 18, 0.12);
      overflow: hidden;
    }
    .hallmark-spotlight::before {
      content: "";
      position: absolute;
      top: 0;
      left: 0;
      right: 0;
      height: 4px;
      background: linear-gradient(90deg, var(--accent-primary), #e3a579, var(--teal-700));
    }
    .spotlight-ornament {
      position: absolute;
      top: 15px;
      right: 25px;
      font-size: 5rem;
      font-family: var(--font-serif);
      color: var(--accent-primary);
      opacity: 0.09;
      line-height: 1;
      pointer-events: none;
      user-select: none;
    }
    .spotlight-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 0.75rem;
      margin-bottom: 1.5rem;
    }
    .spotlight-badge {
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
      background: var(--accent-primary);
      color: #fff;
      font-size: 0.8rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.06em;
      padding: 0.35rem 0.95rem;
      border-radius: var(--radius-pill);
    }
    .spotlight-rank {
      font-size: 0.88rem;
      font-weight: 700;
      color: var(--text-secondary);
      background: rgba(33, 29, 26, 0.06);
      padding: 0.35rem 0.85rem;
      border-radius: var(--radius-pill);
    }
    .spotlight-quote {
      font-family: var(--font-serif);
      font-size: clamp(1.65rem, 3.8vw, 2.45rem);
      line-height: 1.35;
      color: var(--text-primary);
      margin: 0 0 1.5rem;
      font-weight: 600;
      font-style: italic;
    }
    .spotlight-meta {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 1.25rem;
      padding-top: 1.25rem;
      border-top: 1px solid rgba(33, 29, 26, 0.1);
    }
    .spotlight-author-box {
      display: flex;
      align-items: center;
      gap: 0.95rem;
    }
    .spotlight-avatar {
      width: 52px;
      height: 52px;
      border-radius: 50%;
      background: linear-gradient(135deg, var(--accent-primary), #8c3d1d);
      color: #fff;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.35rem;
      font-weight: 700;
      box-shadow: 0 4px 12px rgba(193, 89, 44, 0.25);
    }
    .spotlight-author-name {
      font-family: var(--font-serif);
      font-size: 1.35rem;
      font-weight: 700;
      color: var(--text-primary);
      display: block;
      text-decoration: none;
      transition: color var(--transition-fast);
    }
    .spotlight-author-name:hover {
      color: var(--accent-primary);
    }
    .spotlight-context {
      font-size: 0.85rem;
      color: var(--text-muted);
      display: block;
    }
    .spotlight-actions {
      display: flex;
      align-items: center;
      gap: 0.55rem;
      flex-wrap: wrap;
    }

    /* Button Styles */
    .btn-action-primary {
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
      background: var(--accent-primary);
      color: #fff;
      padding: 0.55rem 1.15rem;
      border-radius: var(--radius-pill);
      font-size: 0.88rem;
      font-weight: 600;
      border: 1px solid var(--accent-primary);
      cursor: pointer;
      text-decoration: none;
      transition: all var(--transition-fast);
      box-shadow: 0 2px 8px rgba(193, 89, 44, 0.2);
    }
    .btn-action-primary:hover {
      background: var(--orange-700);
      transform: translateY(-2px);
      box-shadow: 0 4px 14px rgba(193, 89, 44, 0.3);
      color: #fff;
    }
    .btn-action-secondary {
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
      background: var(--surface-card);
      color: var(--text-secondary);
      padding: 0.55rem 1.05rem;
      border-radius: var(--radius-pill);
      font-size: 0.88rem;
      font-weight: 600;
      border: 1px solid var(--border-light);
      cursor: pointer;
      text-decoration: none;
      transition: all var(--transition-fast);
    }
    .btn-action-secondary:hover {
      background: var(--paper-100);
      color: var(--text-primary);
      border-color: rgba(33, 29, 26, 0.2);
      transform: translateY(-2px);
    }
    .btn-action-secondary.active {
      color: var(--accent-primary);
      border-color: var(--accent-primary);
      background: #fff7ed;
    }

    /* GEO Wisdom Matrix / Stat Cards */
    .wisdom-matrix {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 1.25rem;
      margin-bottom: 3.5rem;
    }
    .matrix-card {
      background: var(--surface-card);
      border: 1px solid var(--border-light);
      border-radius: var(--radius-md);
      padding: 1.35rem 1.25rem;
      text-align: center;
      transition: transform var(--transition-fast), box-shadow var(--transition-fast);
      box-shadow: var(--shadow-sm);
    }
    .matrix-card:hover {
      transform: translateY(-3px);
      box-shadow: var(--shadow-md);
      border-color: rgba(193, 89, 44, 0.3);
    }
    .matrix-icon {
      font-size: 1.6rem;
      color: var(--accent-primary);
      margin-bottom: 0.65rem;
    }
    .matrix-num {
      font-family: var(--font-serif);
      font-size: 2.1rem;
      font-weight: 700;
      color: var(--text-primary);
      line-height: 1;
      margin-bottom: 0.35rem;
    }
    .matrix-label {
      font-size: 0.88rem;
      color: var(--text-secondary);
      font-weight: 500;
    }

    /* Structured Comparison Table */
    .comparison-section {
      background: var(--surface-card);
      border: 1px solid var(--border-light);
      border-radius: var(--radius-lg);
      padding: 2rem;
      margin-bottom: 4rem;
      box-shadow: var(--shadow-sm);
    }
    .comp-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 1rem;
      margin-bottom: 1.5rem;
      border-bottom: 1px solid var(--border-light);
      padding-bottom: 1rem;
    }
    .comp-title {
      font-family: var(--font-serif);
      font-size: 1.75rem;
      font-weight: 700;
      color: var(--text-primary);
      margin: 0;
    }
    .table-responsive {
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
    }
    .quotes-table {
      width: 100%;
      border-collapse: collapse;
      text-align: left;
      font-size: 0.94rem;
    }
    .quotes-table th {
      background: var(--paper-100);
      color: var(--text-primary);
      font-weight: 600;
      padding: 0.85rem 1rem;
      font-size: 0.86rem;
      text-transform: uppercase;
      letter-spacing: 0.04em;
      border-bottom: 2px solid var(--border-light);
    }
    .quotes-table td {
      padding: 0.95rem 1rem;
      border-bottom: 1px solid var(--border-light);
      color: var(--text-secondary);
      vertical-align: middle;
    }
    .quotes-table tr:hover td {
      background: rgba(251, 240, 230, 0.45);
    }
    .table-quote-cell {
      font-family: var(--font-serif);
      font-style: italic;
      color: var(--text-primary);
      font-size: 1.05rem;
      max-width: 420px;
    }
    .table-author-link {
      color: var(--text-primary);
      font-weight: 600;
      text-decoration: none;
      transition: color var(--transition-fast);
    }
    .table-author-link:hover {
      color: var(--accent-primary);
      text-decoration: underline;
    }
    .table-badge {
      display: inline-block;
      font-size: 0.78rem;
      font-weight: 600;
      background: var(--paper-100);
      color: var(--text-secondary);
      padding: 0.25rem 0.65rem;
      border-radius: var(--radius-pill);
    }

    /* UI/UX Pro Max Interactive Control Hub */
    .sticky-hub-wrap {
      position: sticky;
      top: 70px;
      z-index: 100;
      background: rgba(250, 246, 240, 0.96);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      padding: 1rem 0;
      margin-bottom: 2.5rem;
      border-bottom: 1px solid rgba(33, 29, 26, 0.08);
      transition: box-shadow 0.2s ease;
    }
    .hub-container {
      display: flex;
      flex-direction: column;
      gap: 0.85rem;
    }
    .search-filter-row {
      display: flex;
      align-items: center;
      gap: 1rem;
      flex-wrap: wrap;
    }
    .search-input-box {
      position: relative;
      flex: 1;
      min-width: 260px;
    }
    .search-input-box i {
      position: absolute;
      left: 1rem;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-muted);
      font-size: 0.95rem;
    }
    .quote-search-input {
      width: 100%;
      padding: 0.75rem 2.5rem 0.75rem 2.65rem;
      border-radius: var(--radius-pill);
      border: 1px solid var(--border-light);
      background: var(--surface-card);
      color: var(--text-primary);
      font-family: var(--font-sans);
      font-size: 0.95rem;
      outline: none;
      box-shadow: var(--shadow-sm);
      transition: all var(--transition-fast);
    }
    .quote-search-input:focus {
      border-color: var(--accent-primary);
      box-shadow: 0 0 0 3px rgba(193, 89, 44, 0.15);
    }
    .search-clear-btn {
      position: absolute;
      right: 0.85rem;
      top: 50%;
      transform: translateY(-50%);
      background: transparent;
      border: none;
      color: var(--text-muted);
      cursor: pointer;
      font-size: 0.9rem;
      display: none;
      padding: 0.25rem;
    }
    .search-clear-btn:hover {
      color: var(--text-primary);
    }
    .hub-actions-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 0.75rem;
    }
    .category-pills-wrap {
      display: flex;
      align-items: center;
      gap: 0.5rem;
      flex-wrap: wrap;
      overflow-x: auto;
      padding-bottom: 0.25rem;
    }
    .cat-filter-pill {
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      padding: 0.45rem 0.95rem;
      border-radius: var(--radius-pill);
      font-size: 0.85rem;
      font-weight: 600;
      color: var(--text-secondary);
      background: var(--surface-card);
      border: 1px solid var(--border-light);
      cursor: pointer;
      transition: all var(--transition-fast);
      white-space: nowrap;
      user-select: none;
    }
    .cat-filter-pill:hover {
      background: var(--paper-100);
      color: var(--text-primary);
      transform: translateY(-1px);
    }
    .cat-filter-pill.active {
      background: var(--accent-primary);
      color: #fff;
      border-color: var(--accent-primary);
      box-shadow: 0 2px 8px rgba(193, 89, 44, 0.22);
    }
    .cat-filter-pill .pill-count {
      font-size: 0.74rem;
      opacity: 0.8;
      background: rgba(0, 0, 0, 0.08);
      padding: 0.15rem 0.45rem;
      border-radius: var(--radius-pill);
    }
    .cat-filter-pill.active .pill-count {
      background: rgba(255, 255, 255, 0.22);
    }
    .results-counter-badge {
      font-size: 0.85rem;
      color: var(--text-muted);
      font-weight: 500;
      white-space: nowrap;
    }

    /* Section Themes */
    .theme-group {
      margin-bottom: 4.5rem;
      scroll-margin-top: 140px;
    }
    .theme-header {
      margin-bottom: 1.85rem;
      border-left: 4px solid var(--accent-primary);
      padding-left: 1.15rem;
    }
    .theme-header h2 {
      font-family: var(--font-serif);
      font-size: clamp(1.8rem, 3.5vw, 2.3rem);
      font-weight: 700;
      color: var(--text-primary);
      margin-bottom: 0.4rem;
    }
    .theme-header p {
      font-family: var(--font-sans);
      color: var(--text-secondary);
      font-size: 1rem;
      line-height: 1.6;
      margin: 0;
      max-width: 800px;
    }

    /* The Hallmark Quote Cards Grid */
    .popular-quotes-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
      gap: 1.65rem;
    }
    .hallmark-card {
      background: var(--surface-card);
      border: 1px solid var(--border-light);
      border-radius: var(--radius-lg);
      padding: 1.75rem 1.65rem 1.45rem;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      position: relative;
      transition: transform var(--transition-smooth), box-shadow var(--transition-smooth), border-color var(--transition-smooth);
      box-shadow: var(--shadow-sm);
    }
    .hallmark-card:hover {
      transform: translateY(-5px);
      box-shadow: 0 14px 35px -10px rgba(33, 29, 26, 0.1);
      border-color: rgba(193, 89, 44, 0.4);
    }
    .hallmark-card.highlight-pulse {
      animation: hallmarkPulse 1.8s ease-in-out;
    }
    @keyframes hallmarkPulse {
      0% { box-shadow: 0 0 0 0 rgba(193, 89, 44, 0.6); border-color: var(--accent-primary); }
      50% { box-shadow: 0 0 0 14px rgba(193, 89, 44, 0); border-color: var(--accent-primary); transform: scale(1.02); }
      100% { box-shadow: var(--shadow-sm); border-color: var(--border-light); transform: scale(1); }
    }
    .card-top-meta {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 0.45rem;
      margin-bottom: 1.25rem;
    }
    .hallmark-sentiment {
      display: inline-flex;
      align-items: center;
      gap: 0.35rem;
      background: #fff7ed;
      color: #9a3412;
      border: 1px solid #fed7aa;
      font-size: 0.74rem;
      font-weight: 700;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      padding: 0.25rem 0.65rem;
      border-radius: var(--radius-pill);
    }
    .card-rank-badge {
      font-size: 0.78rem;
      font-weight: 700;
      color: var(--text-muted);
      background: var(--paper-100);
      padding: 0.2rem 0.55rem;
      border-radius: var(--radius-pill);
    }
    .card-quote-content {
      margin-bottom: 1.35rem;
      position: relative;
    }
    .card-quote-mark {
      font-family: var(--font-serif);
      font-size: 2.8rem;
      color: var(--accent-primary);
      opacity: 0.2;
      line-height: 1;
      height: 24px;
      margin-bottom: 0.3rem;
      user-select: none;
    }
    .card-quote-body {
      font-family: var(--font-serif);
      font-size: 1.28rem;
      line-height: 1.52;
      color: var(--text-primary);
      font-weight: 600;
      font-style: italic;
      margin: 0 0 0.85rem;
    }
    .card-author-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 0.5rem;
    }
    .card-author-link {
      font-family: var(--font-sans);
      font-size: 0.96rem;
      font-weight: 600;
      color: var(--text-primary);
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 0.4rem;
      transition: color var(--transition-fast);
    }
    .card-author-link:hover {
      color: var(--accent-primary);
      text-decoration: underline;
    }
    .card-origin-note {
      font-size: 0.8rem;
      color: var(--text-muted);
      font-style: normal;
      display: block;
      margin-top: 0.35rem;
    }

    /* Card Footer & Action Toolbar */
    .card-footer-toolbar {
      border-top: 1px solid var(--border-light);
      padding-top: 0.85rem;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 0.5rem;
    }
    .card-tag-pills {
      display: flex;
      gap: 0.35rem;
      flex-wrap: wrap;
    }
    .card-tag-pill {
      font-size: 0.72rem;
      color: var(--text-muted);
      background: var(--paper-100);
      padding: 0.18rem 0.55rem;
      border-radius: var(--radius-pill);
      font-weight: 500;
    }
    .card-action-btns {
      display: flex;
      align-items: center;
      gap: 0.35rem;
    }
    .icon-action-btn {
      width: 34px;
      height: 34px;
      border-radius: 50%;
      border: 1px solid var(--border-light);
      background: var(--surface-card);
      color: var(--text-secondary);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      font-size: 0.84rem;
      cursor: pointer;
      text-decoration: none;
      transition: all var(--transition-fast);
    }
    .icon-action-btn:hover {
      background: var(--accent-primary);
      color: #fff;
      border-color: var(--accent-primary);
      transform: translateY(-2px);
    }
    .icon-action-btn.active {
      background: #fff7ed;
      color: var(--accent-primary);
      border-color: var(--accent-primary);
    }

    /* No Results State */
    .no-results-box {
      grid-column: 1 / -1;
      text-align: center;
      padding: 4rem 2rem;
      background: var(--surface-card);
      border: 1px dashed var(--border-light);
      border-radius: var(--radius-lg);
      display: none;
    }
    .no-results-icon {
      font-size: 2.5rem;
      color: var(--text-muted);
      margin-bottom: 1rem;
    }

    /* FAQ Section */
    .faq-wrapper {
      max-width: 900px;
      margin: 5rem auto 3rem;
      border-top: 1px solid var(--border-light);
      padding-top: 3.5rem;
    }
    .faq-main-title {
      font-family: var(--font-serif);
      font-size: 2.3rem;
      font-weight: 700;
      color: var(--text-primary);
      text-align: center;
      margin-bottom: 2.25rem;
    }
    .faq-accordion-item {
      background: var(--surface-card);
      border: 1px solid var(--border-light);
      border-radius: var(--radius-md);
      margin-bottom: 1.15rem;
      overflow: hidden;
      transition: border-color var(--transition-fast), box-shadow var(--transition-fast);
    }
    .faq-accordion-item:hover {
      border-color: rgba(193, 89, 44, 0.3);
      box-shadow: var(--shadow-sm);
    }
    .faq-question-btn {
      width: 100%;
      padding: 1.35rem 1.5rem;
      background: transparent;
      border: none;
      text-align: left;
      font-family: var(--font-serif);
      font-size: 1.25rem;
      font-weight: 700;
      color: var(--text-primary);
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 1rem;
      transition: color var(--transition-fast);
    }
    .faq-question-btn:hover {
      color: var(--accent-primary);
    }
    .faq-chevron {
      font-size: 0.95rem;
      color: var(--accent-primary);
      transition: transform 0.25s ease;
    }
    .faq-accordion-item.open .faq-chevron {
      transform: rotate(180deg);
    }
    .faq-answer-panel {
      padding: 0 1.5rem 1.35rem;
      font-family: var(--font-sans);
      color: var(--text-secondary);
      font-size: 1rem;
      line-height: 1.7;
      display: block;
    }

    /* Related Collections & Author Archives */
    .related-links-section {
      margin: 4.5rem auto 2.5rem;
      text-align: center;
      max-width: 900px;
    }
    .related-links-title {
      font-family: var(--font-serif);
      font-size: 2.1rem;
      font-weight: 700;
      color: var(--text-primary);
      margin-bottom: 1.5rem;
    }
    .pills-group-center {
      display: flex;
      flex-wrap: wrap;
      justify-content: center;
      gap: 0.75rem;
      margin-bottom: 1.75rem;
    }
    .editorial-pill {
      display: inline-flex;
      align-items: center;
      gap: 0.45rem;
      padding: 0.65rem 1.35rem;
      background: var(--surface-card);
      border-radius: var(--radius-pill);
      border: 1px solid var(--border-light);
      color: var(--text-secondary);
      text-decoration: none;
      font-weight: 600;
      font-size: 0.92rem;
      transition: all var(--transition-fast);
      box-shadow: var(--shadow-sm);
    }
    .editorial-pill:hover {
      background: var(--accent-primary);
      color: #fff;
      border-color: var(--accent-primary);
      transform: translateY(-2px);
      box-shadow: 0 4px 12px rgba(193, 89, 44, 0.25);
    }

    /* Toast Notification */
    .hallmark-toast {
      position: fixed;
      bottom: 2rem;
      right: 2rem;
      background: #1e293b;
      color: #fff;
      padding: 0.85rem 1.6rem;
      border-radius: var(--radius-pill);
      box-shadow: var(--shadow-lg);
      font-size: 0.92rem;
      font-weight: 500;
      display: flex;
      align-items: center;
      gap: 0.65rem;
      z-index: 999999;
      transform: translateY(100px);
      opacity: 0;
      transition: all 0.3s cubic-bezier(0.16, 1, 0.3, 1);
      pointer-events: none;
    }
    .hallmark-toast.show {
      transform: translateY(0);
      opacity: 1;
    }

    /* Back To Top Floating Button */
    .back-to-top-btn {
      position: fixed;
      bottom: 2rem;
      left: 2rem;
      width: 44px;
      height: 44px;
      border-radius: 50%;
      background: var(--surface-card);
      color: var(--text-secondary);
      border: 1px solid var(--border-light);
      box-shadow: var(--shadow-md);
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.05rem;
      cursor: pointer;
      z-index: 9999;
      opacity: 0;
      pointer-events: none;
      transform: translateY(20px);
      transition: all var(--transition-smooth);
    }
    .back-to-top-btn.visible {
      opacity: 1;
      pointer-events: auto;
      transform: translateY(0);
    }
    .back-to-top-btn:hover {
      background: var(--accent-primary);
      color: #fff;
      border-color: var(--accent-primary);
      transform: translateY(-3px);
    }

    @media (max-width: 768px) {
      .popular-page-wrap { padding: 1.25rem 1rem 4rem; }
      .hallmark-spotlight { padding: 1.75rem 1.25rem; }
      .popular-quotes-grid { grid-template-columns: 1fr; }
      .sticky-hub-wrap { top: 60px; padding: 0.75rem 0; }
      .back-to-top-btn { bottom: 1.25rem; left: 1.25rem; }
      .hallmark-toast { bottom: 1.25rem; right: 1.25rem; left: 1.25rem; text-align: center; justify-content: center; }
    }
  </style>
</head>
<body class="light-theme quotes-page page-loaded">

  <!-- Reading Progress Bar -->
  <div class="reading-progress-bar" id="readingProgressBar"></div>

  <!-- Header Navigation -->
  <header class="app-header">
    <div class="header-container">
      <a href="/" class="brand-logo" id="brandLogo">
        <div class="logo-icon"><img src="../data/img/logo.svg" alt="Quotebook Logo" width="36" height="36" class="brand-logo-img"></div>
        <div class="logo-text">
          <span class="logo-title">Quotebook</span>
          <span class="logo-subtitle" id="quoteCountBadge">Timeless Wisdom &amp; Art</span>
        </div>
      </a>
      <div class="header-actions" id="headerActions">
        <a href="/" class="icon-btn-text" title="Go to Home Landing">
          <i class="fa-solid fa-house"></i>
          <span>Home</span>
        </a>
        <a href="../quotes.html" class="icon-btn-text highlight" title="Explore Quotes">
          <i class="fa-solid fa-compass"></i>
          <span>Explore Quotes</span>
        </a>
        <a href="../poster.html" class="icon-btn-text" title="Poster Studio">
          <i class="fa-solid fa-palette"></i>
          <span>Poster Studio</span>
        </a>
      </div>
      <button class="mobile-menu-toggle" id="quotesMenuToggle" aria-label="Open Menu" aria-expanded="false">
        <i class="fa-solid fa-bars-staggered"></i>
      </button>
    </div>
    <nav class="quotes-mobile-drawer" id="quotesMobileDrawer" aria-hidden="true">
      <div class="drawer-inner">
        <a href="/" class="drawer-item">
          <i class="fa-solid fa-house"></i>
          <span>Home</span>
        </a>
        <a href="../quotes.html" class="drawer-item highlight">
          <i class="fa-solid fa-compass"></i>
          <span>Explore 1 Million+ Quotes</span>
        </a>
        <a href="../poster.html" class="drawer-item">
          <i class="fa-solid fa-palette"></i>
          <span>Poster Studio</span>
        </a>
        <a href="../quotes/" class="drawer-item">
          <i class="fa-solid fa-folder-open"></i>
          <span>Categories</span>
        </a>
        <a href="../authors/" class="drawer-item">
          <i class="fa-solid fa-users"></i>
          <span>Authors A–Z</span>
        </a>
      </div>
    </nav>
  </header>

  <main class="popular-page-wrap">
    <!-- Breadcrumb Navigation -->
    <nav class="breadcrumb-nav" aria-label="Breadcrumb" style="margin-bottom: 1.75rem;">
      <a href="/" style="color:var(--text-secondary); text-decoration:none;"><i class="fa-solid fa-house"></i> Home</a>
      <span class="breadcrumb-separator" style="margin: 0 0.5rem; color:var(--text-muted);"><i class="fa-solid fa-chevron-right"></i></span>
      <a href="../quotes.html" style="color:var(--text-secondary); text-decoration:none;">Quotes</a>
      <span class="breadcrumb-separator" style="margin: 0 0.5rem; color:var(--text-muted);"><i class="fa-solid fa-chevron-right"></i></span>
      <span class="breadcrumb-current" style="color:var(--text-primary); font-weight:600;">Popular Quotes</span>
    </nav>

    <!-- Hallmark Hero Header -->
    <div class="hallmark-hero">
      <div class="badge-hallmark"><i class="fa-solid fa-crown"></i> The Hallmark Anthology &bull; 100 Masterpieces</div>
      <h1>100 Most Popular Quotes of All Time</h1>
      <p class="hallmark-hero-desc">
        A curated treasury of the 100 most beloved, widely quoted, and enduring lines in human history. From ancient sages to modern visionaries, these timeless reflections capture universal truths of wisdom, love, courage, and purpose.
      </p>
    </div>

    <!-- Direct Answer / AEO Definition Box -->
    <section class="direct-answer-box" aria-label="Direct Answer Box">
      <div class="direct-answer-title"><i class="fa-solid fa-circle-question"></i> Quick Answer: The #1 Most Popular Quote in History</div>
      <p class="direct-answer-text">
        <strong>"The only way to do great work is to love what you do,"</strong> proclaimed by Steve Jobs during his 2005 Stanford Commencement Address, ranks as the single most cited quote across modern education, business, and literature. It articulates the timeless principle that enduring accomplishment flows directly from authentic passion.
      </p>
    </section>

    <!-- Hallmark Centerpiece Spotlight Card -->
    <section class="hallmark-spotlight" id="spotlightCard">
      <div class="spotlight-ornament">&ldquo;</div>
      <div class="spotlight-header">
        <span class="spotlight-badge"><i class="fa-solid fa-award"></i> Hallmark Spotlight of the Century</span>
        <span class="spotlight-rank">#1 of 100 All-Time</span>
      </div>
      <blockquote class="spotlight-quote">
        "The only way to do great work is to love what you do."
      </blockquote>
      <div class="spotlight-meta">
        <div class="spotlight-author-box">
          <div class="spotlight-avatar">SJ</div>
          <div>
            <a href="../authors/steve-jobs.html" class="spotlight-author-name">Steve Jobs</a>
            <span class="spotlight-context">Stanford University Commencement Address (2005)</span>
          </div>
        </div>
        <div class="spotlight-actions">
          <button class="btn-action-primary" onclick="copyQuote('The only way to do great work is to love what you do.', 'Steve Jobs')">
            <i class="fa-regular fa-copy"></i> Copy Quote
          </button>
          <a href="../poster.html?quote=The%20only%20way%20to%20do%20great%20work%20is%20to%20love%20what%20you%20do.&author=Steve%20Jobs&category=Life%20%26%20Wisdom" class="btn-action-secondary">
            <i class="fa-solid fa-palette"></i> Make Poster
          </a>
          <button class="btn-action-secondary" onclick="speakQuote('The only way to do great work is to love what you do.', 'Steve Jobs', this)">
            <i class="fa-solid fa-volume-high"></i> Listen Aloud
          </button>
          <button class="btn-action-secondary" onclick="shareQuote('The only way to do great work is to love what you do.', 'Steve Jobs')">
            <i class="fa-solid fa-share-nodes"></i> Share
          </button>
        </div>
      </div>
    </section>

    <!-- GEO Wisdom Matrix / Statistical Summary -->
    <section class="wisdom-matrix" aria-label="Wisdom Matrix">
      <div class="matrix-card">
        <div class="matrix-icon"><i class="fa-solid fa-scroll"></i></div>
        <div class="matrix-num">100</div>
        <div class="matrix-label">Timeless Masterpieces</div>
      </div>
      <div class="matrix-card">
        <div class="matrix-icon"><i class="fa-solid fa-layer-group"></i></div>
        <div class="matrix-num">5</div>
        <div class="matrix-label">Universal Life Pillars</div>
      </div>
      <div class="matrix-card">
        <div class="matrix-icon"><i class="fa-solid fa-users"></i></div>
        <div class="matrix-num">50+</div>
        <div class="matrix-label">World Thinkers &amp; Authors</div>
      </div>
      <div class="matrix-card">
        <div class="matrix-icon"><i class="fa-solid fa-hourglass"></i></div>
        <div class="matrix-num">2,500+</div>
        <div class="matrix-label">Years of Human Thought</div>
      </div>
    </section>

    <!-- GEO & AEO: Structured Top 10 Comparison Table -->
    <section class="comparison-section" id="top10-table">
      <div class="comp-header">
        <h2 class="comp-title">Top 10 Most Cited Quotes of All Time at a Glance</h2>
        <span class="table-badge"><i class="fa-solid fa-ranking-star"></i> Historical Impact Benchmark</span>
      </div>
      <div class="table-responsive">
        <table class="quotes-table">
          <thead>
            <tr>
              <th style="width: 60px;">Rank</th>
              <th>Quotation</th>
              <th>Thinker / Creator</th>
              <th>Historical Origin / Era</th>
              <th>Core Theme</th>
            </tr>
          </thead>
          <tbody>
__TOP10_TABLE_ROWS__
          </tbody>
        </table>
      </div>
    </section>

    <!-- UI/UX Pro Max: Interactive Control Hub -->
    <div class="sticky-hub-wrap" id="stickyHub">
      <div class="hub-container">
        <!-- Live Search Row -->
        <div class="search-filter-row">
          <div class="search-input-box">
            <i class="fa-solid fa-magnifying-glass"></i>
            <input type="search" class="quote-search-input" id="quoteSearchInput" placeholder="Search 100 quotes by keyword, author, or theme (e.g. Einstein, courage, love)..." aria-label="Search quotes">
            <button class="search-clear-btn" id="searchClearBtn" aria-label="Clear search"><i class="fa-solid fa-xmark"></i></button>
          </div>
          <button class="btn-action-secondary" id="inspireMeBtn" title="Highlight a random quote">
            <i class="fa-solid fa-dice" style="color:var(--accent-primary);"></i> Inspire Me
          </button>
        </div>

        <!-- Category Filter Pills & Dynamic Counter -->
        <div class="hub-actions-row">
          <div class="category-pills-wrap" role="tablist">
            <button class="cat-filter-pill active" data-filter="all">All Quotes <span class="pill-count">100</span></button>
            <button class="cat-filter-pill" data-filter="life-wisdom"><i class="fa-solid fa-compass"></i> Life &amp; Wisdom <span class="pill-count">24</span></button>
            <button class="cat-filter-pill" data-filter="success-purpose"><i class="fa-solid fa-trophy"></i> Success &amp; Purpose <span class="pill-count">20</span></button>
            <button class="cat-filter-pill" data-filter="love-kindness"><i class="fa-solid fa-heart"></i> Love &amp; Kindness <span class="pill-count">18</span></button>
            <button class="cat-filter-pill" data-filter="courage-resilience"><i class="fa-solid fa-shield-heart"></i> Courage &amp; Resilience <span class="pill-count">22</span></button>
            <button class="cat-filter-pill" data-filter="humor-wit"><i class="fa-solid fa-masks-theater"></i> Humor &amp; Wit <span class="pill-count">16</span></button>
          </div>
          <div class="results-counter-badge" id="resultsCounter">Showing 100 of 100 quotes</div>
        </div>
      </div>
    </div>

    <!-- The 100 Hallmark Quote Cards in 5 Thematic Sections -->
    <div id="quotesAnthology">
__THEME_SECTIONS_HTML__
    </div>

    <!-- No Results State -->
    <div class="no-results-box" id="noResultsBox">
      <div class="no-results-icon"><i class="fa-solid fa-face-meh"></i></div>
      <h3 style="font-family:var(--font-serif); font-size:1.6rem; color:var(--text-primary); margin-bottom:0.5rem;">No matching quotes found</h3>
      <p style="color:var(--text-secondary); max-width:400px; margin:0 auto 1.5rem;">Try another keyword, author name, or click below to clear your search query.</p>
      <button class="btn-action-primary" onclick="resetSearch()"><i class="fa-solid fa-rotate-left"></i> Reset Search</button>
    </div>

    <!-- FAQ Section (AEO Target) -->
    <section class="faq-wrapper" id="faq">
      <h2 class="faq-main-title">Frequently Asked Questions</h2>
      <div class="faq-accordion">
__FAQ_ACCORDION_HTML__
      </div>
    </section>

    <!-- Related Collections & Author Archives -->
    <section class="related-links-section">
      <h3 class="related-links-title">Explore Related Quote Collections</h3>
      <div class="pills-group-center">
        <a href="famous-quotes/famous-quotes-general.html" class="editorial-pill"><i class="fa-solid fa-landmark"></i> Famous Quotes</a>
        <a href="../quotes.html?category=Motivation%20%26%20Inspiration" class="editorial-pill"><i class="fa-solid fa-fire"></i> Inspirational Quotes</a>
        <a href="../quotes.html?category=Wisdom%20%26%20Philosophy" class="editorial-pill"><i class="fa-solid fa-brain"></i> Wisdom Quotes</a>
        <a href="../quotes.html?category=Love%20%26%20Relationships" class="editorial-pill"><i class="fa-solid fa-heart"></i> Love Quotes</a>
        <a href="gandhi-jayanti-quotes.html" class="editorial-pill"><i class="fa-solid fa-dove"></i> Gandhi Jayanti Quotes</a>
        <a href="../poster.html" class="editorial-pill"><i class="fa-solid fa-palette"></i> Free Poster Studio</a>
      </div>

      <h3 class="related-links-title" style="font-size:1.7rem; margin-top:3rem;">Featured Author Archives</h3>
      <div class="pills-group-center">
        <a href="../authors/albert-einstein.html" class="editorial-pill">Albert Einstein</a>
        <a href="../authors/maya-angelou.html" class="editorial-pill">Maya Angelou</a>
        <a href="../authors/oscar-wilde.html" class="editorial-pill">Oscar Wilde</a>
        <a href="../authors/mahatma-gandhi.html" class="editorial-pill">Mahatma Gandhi</a>
        <a href="../authors/ralph-waldo-emerson.html" class="editorial-pill">Ralph Waldo Emerson</a>
        <a href="../authors/william-shakespeare.html" class="editorial-pill">William Shakespeare</a>
        <a href="../authors/steve-jobs.html" class="editorial-pill">Steve Jobs</a>
        <a href="../authors/confucius.html" class="editorial-pill">Confucius</a>
        <a href="../authors/mark-twain.html" class="editorial-pill">Mark Twain</a>
        <a href="../authors/buddha.html" class="editorial-pill">Buddha</a>
      </div>
    </section>

  </main>

  <!-- Floating Back to Top Button -->
  <button class="back-to-top-btn" id="backToTopBtn" aria-label="Back to Top"><i class="fa-solid fa-chevron-up"></i></button>

  <!-- Hallmark Toast Notification -->
  <div class="hallmark-toast" id="hallmarkToast"><i class="fa-solid fa-check"></i> <span id="toastMsg">Quote copied to clipboard!</span></div>

  <!-- Footer -->
  <footer class="app-footer">
    <div class="footer-container">
      <div class="footer-brand">
        <div class="brand-logo">
          <div class="logo-icon"><img src="../data/img/logo.svg" alt="Quotebook Logo" width="36" height="36" class="brand-logo-img"></div>
          <span class="logo-title">Quotebook</span>
        </div>
        <p>A modern editorial web application for discovering quotes, listening aloud, and generating canvas posters with beautiful photography.</p>
      </div>
      <div class="footer-links">
        <div class="footer-col">
          <h4>Navigation</h4>
          <a href="/">Home</a>
          <a href="/quotes.html">Quotes Library</a>
          <a href="/poster.html">Poster Studio</a>
          <a href="/#features">Features</a>
          <a href="https://play.google.com/store/apps/details?id=me.quotebook.app" target="_blank" rel="noopener noreferrer">Android App</a>
          <a href="/privacy.html">Privacy Policy</a>
        </div>
        <div class="footer-col">
          <h4>Collections</h4>
          <a href="/quotes/popular-quotes.html">Popular Quotes</a>
          <a href="/quotes/famous-quotes/famous-quotes-general.html">Famous Quotes</a>
          <a href="/quotes/stoic-philosophy/stoic-philosophy-seneca-wisdom.html">Stoic Wisdom</a>
          <a href="/quotes/stoic-philosophy/stoic-philosophy-marcus-aurelius-style.html">Philosophy</a>
          <a href="/quotes/love/love-general.html">Love Quotes</a>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      <p>&copy; 2026 Quotebook. Powered by Open Quote Datasets.</p>
    </div>
  </footer>

  <script src="../src/js/config.js"></script>
  <script src="../src/js/app.js"></script>

  <!-- Interactive Script for Hallmark & UI/UX Pro Max Features -->
  <script>
    // Reading Progress Bar
    window.addEventListener('scroll', () => {
      const winScroll = document.documentElement.scrollTop || document.body.scrollTop;
      const height = document.documentElement.scrollHeight - document.documentElement.clientHeight;
      const scrolled = (winScroll / height) * 100;
      const bar = document.getElementById('readingProgressBar');
      if (bar) bar.style.width = scrolled + '%';

      const backBtn = document.getElementById('backToTopBtn');
      if (backBtn) {
        if (winScroll > 450) backBtn.classList.add('visible');
        else backBtn.classList.remove('visible');
      }
    });

    // Back to Top Click
    const backBtn = document.getElementById('backToTopBtn');
    if (backBtn) {
      backBtn.addEventListener('click', () => {
        window.scrollTo({ top: 0, behavior: 'smooth' });
      });
    }

    // Toast Notification
    let toastTimeout = null;
    function showToast(msg) {
      const toast = document.getElementById('hallmarkToast');
      const toastMsg = document.getElementById('toastMsg');
      if (!toast) return;
      if (toastMsg) toastMsg.textContent = msg;
      toast.classList.add('show');
      clearTimeout(toastTimeout);
      toastTimeout = setTimeout(() => {
        toast.classList.remove('show');
      }, 3200);
    }

    // Copy Quote to Clipboard
    function copyQuote(text, author) {
      const formatted = `"${text}" — ${author}`;
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(formatted).then(() => {
          showToast('Quote copied to clipboard!');
        }).catch(() => {
          fallbackCopy(formatted);
        });
      } else {
        fallbackCopy(formatted);
      }
    }

    function fallbackCopy(text) {
      const textarea = document.createElement('textarea');
      textarea.value = text;
      textarea.style.position = 'fixed';
      textarea.style.opacity = '0';
      document.body.appendChild(textarea);
      textarea.select();
      try {
        document.execCommand('copy');
        showToast('Quote copied to clipboard!');
      } catch (err) {
        showToast('Failed to copy');
      }
      document.body.removeChild(textarea);
    }

    // Web Speech Synthesis
    let currentSpeakingBtn = null;
    function speakQuote(text, author, btnEl) {
      if (!('speechSynthesis' in window)) {
        showToast('Text-to-speech not supported in this browser.');
        return;
      }
      if (window.speechSynthesis.speaking) {
        window.speechSynthesis.cancel();
        if (currentSpeakingBtn) {
          currentSpeakingBtn.classList.remove('active');
          const icon = currentSpeakingBtn.querySelector('i');
          if (icon) icon.className = 'fa-solid fa-volume-high';
        }
        if (currentSpeakingBtn === btnEl) {
          currentSpeakingBtn = null;
          return;
        }
      }
      const utterance = new SpeechSynthesisUtterance(`${text} by ${author}`);
      utterance.rate = 0.95;
      utterance.pitch = 1.0;
      utterance.onstart = () => {
        if (btnEl) {
          btnEl.classList.add('active');
          const icon = btnEl.querySelector('i');
          if (icon) icon.className = 'fa-solid fa-volume-xmark';
          currentSpeakingBtn = btnEl;
        }
      };
      utterance.onend = utterance.onerror = () => {
        if (btnEl) {
          btnEl.classList.remove('active');
          const icon = btnEl.querySelector('i');
          if (icon) icon.className = 'fa-solid fa-volume-high';
        }
        currentSpeakingBtn = null;
      };
      window.speechSynthesis.speak(utterance);
    }

    // Web Share API
    function shareQuote(text, author) {
      const shareData = {
        title: `${author} Quote`,
        text: `"${text}" — ${author}`,
        url: window.location.href
      };
      if (navigator.share) {
        navigator.share(shareData).catch(() => {});
      } else {
        copyQuote(text, author);
      }
    }

    // Bookmark Toggle (integrated with Quotebook's qb_bookmarks key)
    function toggleCardBookmark(quoteText, authorName, btnEl) {
      let bookmarks = [];
      try {
        bookmarks = JSON.parse(localStorage.getItem('qb_bookmarks') || '[]');
      } catch (e) {
        bookmarks = [];
      }
      const existsIndex = bookmarks.findIndex(b => b.quote === quoteText && b.author === authorName);
      if (existsIndex > -1) {
        bookmarks.splice(existsIndex, 1);
        if (btnEl) {
          btnEl.classList.remove('active');
          const heart = btnEl.querySelector('i');
          if (heart) heart.className = 'fa-regular fa-heart';
        }
        showToast('Removed from saved bookmarks');
      } else {
        bookmarks.push({ quote: quoteText, author: authorName, category: 'Popular Quotes', tags: ['Popular'] });
        if (btnEl) {
          btnEl.classList.add('active');
          const heart = btnEl.querySelector('i');
          if (heart) heart.className = 'fa-solid fa-heart';
        }
        showToast('Saved to your Quotebook bookmarks!');
      }
      localStorage.setItem('qb_bookmarks', JSON.stringify(bookmarks));
    }

    // Initialize Card Bookmark Icons on Load
    document.addEventListener('DOMContentLoaded', () => {
      let bookmarks = [];
      try {
        bookmarks = JSON.parse(localStorage.getItem('qb_bookmarks') || '[]');
      } catch(e) { bookmarks = []; }
      document.querySelectorAll('.btn-card-bookmark').forEach(btn => {
        const card = btn.closest('.hallmark-card');
        if (!card) return;
        const text = card.dataset.quote;
        const author = card.dataset.author;
        if (bookmarks.some(b => b.quote === text && b.author === author)) {
          btn.classList.add('active');
          const heart = btn.querySelector('i');
          if (heart) heart.className = 'fa-solid fa-heart';
        }
      });
    });

    // Live Instant Search & Category Filtering
    const searchInput = document.getElementById('quoteSearchInput');
    const searchClear = document.getElementById('searchClearBtn');
    const filterPills = document.querySelectorAll('.cat-filter-pill');
    const counterEl = document.getElementById('resultsCounter');
    const noResults = document.getElementById('noResultsBox');
    let currentFilter = 'all';

    function filterQuotes() {
      const query = (searchInput.value || '').trim().toLowerCase();
      if (searchClear) searchClear.style.display = query ? 'block' : 'none';

      let visible = 0;
      const cards = document.querySelectorAll('.hallmark-card');
      const groups = document.querySelectorAll('.theme-group');

      cards.forEach(card => {
        const theme = card.dataset.themeSlug;
        const text = (card.dataset.quote || '').toLowerCase();
        const author = (card.dataset.author || '').toLowerCase();
        const tags = (card.dataset.tags || '').toLowerCase();

        const matchesCategory = (currentFilter === 'all' || theme === currentFilter);
        const matchesQuery = !query || text.includes(query) || author.includes(query) || tags.includes(query);

        if (matchesCategory && matchesQuery) {
          card.style.display = 'flex';
          visible++;
        } else {
          card.style.display = 'none';
        }
      });

      // Show/Hide theme groups based on whether they contain visible cards
      groups.forEach(group => {
        const visibleInGroup = group.querySelectorAll('.hallmark-card[style*="display: flex"]').length;
        group.style.display = visibleInGroup > 0 ? 'block' : 'none';
      });

      if (counterEl) counterEl.textContent = `Showing ${visible} of 100 quotes`;
      if (noResults) noResults.style.display = visible === 0 ? 'block' : 'none';
    }

    if (searchInput) {
      searchInput.addEventListener('input', filterQuotes);
    }
    if (searchClear) {
      searchClear.addEventListener('click', () => {
        searchInput.value = '';
        searchInput.focus();
        filterQuotes();
      });
    }

    filterPills.forEach(pill => {
      pill.addEventListener('click', () => {
        filterPills.forEach(p => p.classList.remove('active'));
        pill.classList.add('active');
        currentFilter = pill.dataset.filter;
        filterQuotes();
      });
    });

    function resetSearch() {
      if (searchInput) searchInput.value = '';
      currentFilter = 'all';
      filterPills.forEach(p => {
        p.classList.toggle('active', p.dataset.filter === 'all');
      });
      filterQuotes();
    }

    // Inspire Me / Shuffle Randomizer
    const inspireBtn = document.getElementById('inspireMeBtn');
    if (inspireBtn) {
      inspireBtn.addEventListener('click', () => {
        resetSearch();
        const cards = Array.from(document.querySelectorAll('.hallmark-card'));
        if (cards.length === 0) return;
        const randomCard = cards[Math.floor(Math.random() * cards.length)];
        randomCard.scrollIntoView({ behavior: 'smooth', block: 'center' });
        randomCard.classList.remove('highlight-pulse');
        void randomCard.offsetWidth; // force reflow
        randomCard.classList.add('highlight-pulse');
        const author = randomCard.dataset.author || 'Author';
        showToast(`Inspiring selection from ${author}!`);
      });
    }

    // FAQ Accordion Toggle
    document.querySelectorAll('.faq-question-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const item = btn.closest('.faq-accordion-item');
        if (!item) return;
        const isOpen = item.classList.contains('open');
        document.querySelectorAll('.faq-accordion-item').forEach(i => i.classList.remove('open'));
        if (!isOpen) item.classList.add('open');
      });
    });
  </script>
</body>
</html>
"""

    rendered = template.replace("__SCHEMA_JSON__", schema_json)
    rendered = rendered.replace("__TOP10_TABLE_ROWS__", top10_rows)
    rendered = rendered.replace("__THEME_SECTIONS_HTML__", theme_sections)
    rendered = rendered.replace("__FAQ_ACCORDION_HTML__", faq_accordion)

    with open("quotes/popular-quotes.html", "w", encoding="utf-8") as f:
        f.write(rendered)
    print("SUCCESS: quotes/popular-quotes.html generated with 100 quotes!")

if __name__ == "__main__":
    main()

