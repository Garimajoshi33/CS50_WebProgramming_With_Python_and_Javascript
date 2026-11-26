# CS50W – Web Programming with Python and JavaScript

This repository contains my implementations of the five projects from Harvard University's **CS50's Web Programming with Python and JavaScript** course. Each project explores different aspects of web development, using technologies such as Python, Django, JavaScript, HTML, and CSS.

## Projects Overview

| Project | Description | Demonstration |
|---|---|---|
| **Project 0 – Search** | Google-inspired search engine interface with regular, image, and advanced search. | [YouTube Demo]([(https://youtu.be/xwtaK2XgO2g)]) |
| **Project 1 – Wiki** | Wikipedia-like encyclopedia supporting entry creation, editing, and searching. | [YouTube Demo](ADD_LINK_HERE) |
| **Project 2 – Commerce** | E-commerce auction platform with listings, bidding, watchlists, and comments. | [YouTube Demo](ADD_LINK_HERE) |
| **Project 3 – Mail** | Single-page email client for sending, receiving, replying to, and managing emails. | [YouTube Demo](ADD_LINK_HERE) |
| **Project 4 – Network** | Social networking platform featuring posts, profiles, followers, and likes. | [YouTube Demo](ADD_LINK_HERE) |

Each project has its own folder containing the source code and a dedicated README with its features, technologies, and setup instructions.


# Project 0: Search – CS50W

A front-end recreation of Google Search, Google Image Search, and Google Advanced Search, developed for **CS50's Web Programming with Python and JavaScript** by Harvard University.

## Features

- **Google Search:** Search queries with a centered, rounded search bar.
- **Image Search:** Search for images using Google's Image Search.
- **Advanced Search:** Search using four filters:
  - All these words
  - This exact word or phrase
  - Any of these words
  - None of these words
- **I'm Feeling Lucky:** Directly opens the first Google search result.
- **Navigation:** Links between all three search pages.
- **Google-inspired UI:** Styling that resembles Google's interface.

## Technologies Used

- HTML5
- CSS3
- SCSS

## Project Structure

```text
search/
├── index.html
├── image-search.html
├── advanced-search.html
├── index.css
├── index.scss
└── index.css.map
```

## How to Run

1. Clone or download the repository.
2. Open `index.html` in a web browser.
3. Navigate between the three pages and perform searches.

**Note:** An internet connection is required to access Google's search results.

**Course:** [CS50's Web Programming with Python and JavaScript](https://cs50.harvard.edu/web/) – Harvard University


# Project 1: Wiki – CS50W

A Wikipedia-like online encyclopedia built using Django, allowing users to create, view, search, edit, and explore encyclopedia entries.

## Features

- **Entry Pages:** View encyclopedia entries with Markdown content converted into HTML.
- **Index Page:** Browse all available entries through clickable links.
- **Search:** Search entries by title, with matching results displayed for partial queries.
- **Create New Page:** Create entries using Markdown, with duplicate-title validation.
- **Edit Page:** Edit existing entries with their current Markdown content pre-filled.
- **Random Page:** Navigate to a randomly selected encyclopedia entry.
- **Error Handling:** Display an error page when an entry does not exist.

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- Markdown2
- SQLite

## Project Structure

```text
wiki/
├── encyclopedia/  # Django application, views, URLs and templates
├── entries/       # Markdown files for encyclopedia entries
├── wiki/          # Django project configuration
├── venv/          # Python virtual environment
├── manage.py      # Django management script
├── db.sqlite3     # SQLite database
└── .gitignore
```

## How to Run

1. Navigate to the project directory.
2. Activate the virtual environment.
3. Install dependencies using `pip install django markdown2`.
4. Run database migrations:

   ```bash
   python manage.py migrate
   ```

5. Start the development server:

   ```bash
   python manage.py runserver
   ```

6. Open `http://127.0.0.1:8000/` in your browser.

## Course

[CS50's Web Programming with Python and JavaScript](https://cs50.harvard.edu/web/) – Harvard University

**Assignment:** Project 1 – Wiki



# Project 2: Commerce – CS50W

An eBay-like e-commerce auction website built using Django, where users can create auction listings, place bids, add comments, and manage their watchlists.

## Features

- **User Authentication:** Register, log in, and log out.
- **Create Listing:** Create auction listings with a title, description, starting bid, and optional image and category.
- **Active Listings:** Browse all currently active auctions and view their details and current prices.
- **Bidding:** Place bids on listings, with validation to ensure each bid meets the minimum requirements.
- **Watchlist:** Add listings to or remove them from a personal watchlist.
- **Comments:** Add comments to listings and view existing comments.
- **Close Auction:** Listing creators can close auctions and determine the highest bidder as the winner.
- **Categories:** Browse listings by category.
- **Django Admin:** Manage listings, bids, and comments through the admin interface.

## Technologies Used

- Python
- Django
- HTML5
- CSS3
- SQLite

## Project Structure

commerce/
├── auctions/       # Auction application, models, views and templates
├── commerce/       # Django project configuration
├── venv/           # Python virtual environment
├── db.sqlite3      # SQLite database
├── manage.py       # Django management script
└── .gitignore

## How to Run

1. Navigate to the project directory.
2. Activate the virtual environment.
3. Install Django:
   `pip install django`
4. Apply database migrations:
   `python manage.py makemigrations auctions`
   `python manage.py migrate`
5. Start the development server:
   `python manage.py runserver`
6. Open `http://127.0.0.1:8000/` in your browser.

## Course

[CS50's Web Programming with Python and JavaScript](https://cs50.harvard.edu/web/) – Harvard University

**Assignment:** Project 2 – Commerce


# Project 3: Mail – CS50W

A single-page email client built using Django and JavaScript, allowing users to send, receive, view, and manage emails through API requests.

## Features

- **Send Mail:** Compose and send emails with recipients, subject, and message body.
- **Mailbox:** View Inbox, Sent, and Archived emails.
- **View Email:** Open emails to view sender, recipients, subject, timestamp, and body. Emails are automatically marked as read.
- **Archive & Unarchive:** Archive received emails and restore archived emails.
- **Reply:** Reply to emails with pre-filled recipient, subject, and original message content.
- **Dynamic Interface:** Navigate between mailboxes and compose emails without reloading the page.

## Technologies Used

- Python
- Django
- JavaScript
- HTML5
- CSS3
- SQLite
- Fetch API (JSON)

## Project Structure

```text
mail/
├── mail/          # Email application, templates and static files
├── project3/      # Django project configuration
├── db.sqlite3     # SQLite database
├── manage.py      # Django management script
└── .gitignore
```

## How to Run

1. Navigate to the project directory.
2. Activate your virtual environment.
3. Install Django:

   ```bash
   pip install django
   ```

4. Create and apply migrations:

   ```bash
   python manage.py makemigrations mail
   python manage.py migrate
   ```

5. Start the development server:

   ```bash
   python manage.py runserver
   ```

6. Open `http://127.0.0.1:8000/` in your browser and register an account.

**Note:** Emails are stored within the application's database and are not delivered to external email servers.

## Course

[CS50's Web Programming with Python and JavaScript](https://cs50.harvard.edu/web/) – Harvard University

**Assignment:** Project 3 – Mail


# Project 4: Network – CS50W

A Threads-like social networking web application built using Django and JavaScript, allowing users to create posts, follow other users, and interact through likes.

## Features

- **User Authentication:** Register, log in, and log out.
- **New Post:** Create text-based posts.
- **All Posts:** View posts from all users, with the newest posts displayed first.
- **Profile Page:** View a user's posts, follower count, and following count.
- **Follow & Unfollow:** Follow other users or unfollow them from their profiles.
- **Following Feed:** View posts from users you follow.
- **Pagination:** Display posts 10 at a time with Next and Previous navigation.
- **Edit Post:** Edit your own posts without reloading the entire page.
- **Like & Unlike:** Like or unlike posts asynchronously and update like counts without a page reload.

## Technologies Used

- Python
- Django
- JavaScript
- HTML5
- CSS3
- Bootstrap
- SQLite
- Fetch API

## Project Structure

network/
├── network/       # Social networking application
├── project4/      # Django project configuration
├── venv/          # Python virtual environment
├── db.sqlite3     # SQLite database
├── manage.py      # Django management script
└── .gitignore

## How to Run

1. Navigate to the project directory.
2. Activate the virtual environment.
3. Install Django:
   `pip install django`
4. Apply database migrations:
   `python manage.py makemigrations network`
   `python manage.py migrate`
5. Start the development server:
   `python manage.py runserver`
6. Open `http://127.0.0.1:8000/` in your browser and register an account.

## Course

[CS50's Web Programming with Python and JavaScript](https://cs50.harvard.edu/web/) – Harvard University

**Assignment:** Project 4 – Network
