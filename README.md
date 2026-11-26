# Project 0: Search – CS50W

A front-end implementation of Google Search, Google Image Search, and Google Advanced Search, developed as part of **CS50’s Web Programming with Python and JavaScript** by Harvard University.

## Overview

This project recreates Google's search interface using HTML and CSS. It allows users to perform regular text searches, image searches, and advanced searches, along with directly accessing the first search result.

## Features

- **Google Search:** A centered search bar with rounded corners that accepts queries and redirects users to Google's search results.
- **Google Image Search:** Allows users to search for images using Google's Image Search.
- **Google Advanced Search:** Provides four search options:
  - All these words
  - This exact word or phrase
  - Any of these words
  - None of these words
- **I'm Feeling Lucky:** Redirects users directly to the first Google search result, bypassing the standard results page.
- **Navigation:** Links between the regular search, image search, and advanced search pages.
- **Google-inspired Design:** Clean layout, centered search elements, rounded search bar, and styling inspired by Google's interface.

## Technologies Used

- HTML5
- CSS3
- SCSS

## Project Structure

```text
search/
│
├── index.html            # Main Google Search page
├── image-search.html     # Google Image Search page
├── advanced-search.html  # Google Advanced Search page
├── index.css             # Compiled CSS stylesheet
├── index.scss            # SCSS source stylesheet
└── index.css.map         # CSS source map
```

## How to Run

1. Clone or download the repository.
2. Navigate to the `search` folder.
3. Open `index.html` in any modern web browser.
4. Use the navigation links to access Image Search and Advanced Search.

**Note:** Search queries are submitted directly to Google's search endpoints using HTML forms and GET parameters. An active internet connection is required for search functionality.

## Course Information

**Course:** [CS50's Web Programming with Python and JavaScript](https://cs50.harvard.edu/web/)  
**Institution:** Harvard University  
**Assignment:** Project 0 – Search
