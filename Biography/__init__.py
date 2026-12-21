# Here we define our flask app

from flask import Flask, render_template, abort

# Create app
app = Flask(__name__)

# Projects
projects = [
    {
        "name": "Discussion forum",
        "thumb": "img/Discussion_forum.png",
        "hero": "img/Discussion_forum.png",
        "categories": ["Flask", "MongoDB"],
        "slug": "discussion_forum",
    },
    {
        "name": "Daily tasks",
        "thumb": "img/daily_tasks_overview.png",
        "hero": "img/daily_tasks.png",
        "categories": ["Flask", "MongoDB"],
        "slug": "daily-tasks",
    },
    {
        "name": "My Cinema",
        "thumb": "img/my_cinema_register.png",
        "hero": "img/my_cinema_detailpage.png",
        "categories": ["Flask", "MongoDB"],
        "slug": "my_cinema",
    },
    {
        "name": "Warehouse REST API",
        "thumb": "img/warehouse.png",
        "hero": "img/warehouse.png",
        "categories": ["REST API","SQLite & Docker"],
        "slug": "warehouse",
    },
    {
        "name": "Wiki Encyclopedia",
        "thumb": "img/Wiki1.png",
        "hero": "img/Wiki2.png",
        "categories": ["Django","Markdown"],
        "slug": "wiki",
    },
        {
        "name": "My Noteblock",
        "thumb": "img/noteblock1.png",
        "hero": "img/noteblock2.png",
        "categories": ["React","Mock API"],
        "slug": "noteblock",
    },
        {
        "name": "A.I. Code-Generator",
        "thumb": "img/AIcodegenerator2.png",
        "hero": "img/AIcodegenerator3.png",
        "categories": ["Django","OpenAI"],
        "slug": "AIcodegenerator",
    },       
        {
        "name": "Auction Marketplace",
        "thumb": "img/Marketplace_.png",
        "hero": "vid/Marketplace_demo_small.mp4",
        "categories": ["Django","SQLite"],
        "slug": "AuctionMarketplace",
    },
    {
        "name": "Mailbox",
        "thumb": "img/Mailbox1.png",
        "hero": "img/Mailbox2.png",
        "categories": ["Django","JavaScript"],
        "slug": "Mailbox",
    },
    {
        "name": "Solar System Simulation",
        "thumb": "img/planet2.png",
        "hero": "img/planet2.png",
        "categories": ["JavaScript", "EdTech"],
        "slug": "SimulationGame",
    },
    {
        "name": "Fibonacci Grid Algorithm",
        "thumb": "img/Fibgame1.png",
        "hero": "img/Fibgame2.png",
        "categories": ["Python","Tkinter"],
        "slug": "fibonacci",
    },
    {
        "name": "Social Network",
        "thumb": "img/Network1.png",
        "hero": "vid/Network_vid_.mp4",
        "categories": ["Django","JavaScript (SPA)"],
        "slug": "Network",
    },
    {
        "name": "Music Recording Studio",
        "thumb": "img/Studios1.png",
        "hero": "img/Studios2.png",
        "categories": ["Django","JavaScript"],
        "slug": "Studio",
    },
    {
        "name": "School's Out (LMS)",
        "thumb": "img/LMS.png",
        "hero": "img/LMS.png",
        "categories": ["Django","React (MUI)"],
        "slug": "LMS",
    },
    {
        "name": "Weight Consultant Platform",
        "thumb": "img/diet2.png",
        "hero": "img/diet1.png",
        "categories": ["Django","Wagtail CMS"],
        "slug": "WeightConsultant",
        "prod": "https://www.mylifeslimpurmerend.nl/",
    }
]

# change the list to a dictionary of dictionaries:
slug_to_project = { project["slug"]: project for project in projects }



# homepage
@app.route("/")
def home():
    return render_template("home.html", projects=projects)

# about page
@app.route("/about")
def about():
    return render_template("about.html")

# contact page
@app.route("/contact")
def contact():
    return render_template("contact.html")

# route for the invidual project pages
@app.route("/project/<string:slug>")
def project(slug):
    if slug not in slug_to_project:
        abort(404)
    return render_template(
        f"project_{slug}.html",
        project=slug_to_project[slug]
    )

@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404
