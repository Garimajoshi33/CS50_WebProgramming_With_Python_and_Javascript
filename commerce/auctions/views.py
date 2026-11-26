from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render
from django.shortcuts import redirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required

from .models import User, Listing, Bid, Comment, Category, WatchList
from .forms import CreateListingForm


def index(request):
    return render(request, "auctions/index.html", 
    {"listings": Listing.objects.filter(sold=False)
    })


def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")


@login_required
def create_listing(request):
    if request.method == "POST":
        form = CreateListingForm(request.POST)

        if form.is_valid():
            category_id = request.POST.get("categories")

            if not category_id:
                return render(request, "auctions/create_listing.html", {
                    "listing_form": form,
                    "categories": Category.objects.all(),
                    "error": "Please select a category."
                })

            try:
                category = Category.objects.get(id=category_id)
            except Category.DoesNotExist:
                return render(request, "auctions/create_listing.html", {
                    "listing_form": form,
                    "categories": Category.objects.all(),
                    "error": "Please select a valid category."
                })

            Listing.objects.create(
                user=request.user,
                title=form.cleaned_data["title"],
                description=form.cleaned_data["description"],
                price=form.cleaned_data["bid"],
                image_url=form.cleaned_data["image_url"],
                category=category
            )

            return HttpResponseRedirect(reverse("index"))

        return render(request, "auctions/create_listing.html", {
            "listing_form": form,
            "categories": Category.objects.all()
        })

    return render(request, "auctions/create_listing.html", {
        "listing_form": CreateListingForm(),
        "categories": Category.objects.all()
    })
@login_required
def listing_info(request, listing_id):
    listing = Listing.objects.get(id=listing_id)
    user = request.user
    is_owner = True if listing.user == user else False
    category = Category.objects.get(category=listing.category)
    comments = Comment.objects.filter(listing=listing.id)
    watching = WatchList.objects.filter(user = user, listing = listing)
    if watching:
        watching = WatchList.objects.get(user = user, listing = listing)

    return listing, user, is_owner, category, comments, watching

@login_required
def listing(request, listing_id):
    info = listing_info(request, listing_id)
    listing, user, is_owner, category = info[0], info[1], info[2], info[3]

    if request.method == "POST":
        comment = request.POST.get("comment", "").strip()

        if comment:
            Comment.objects.create(
                user=user,
                listing=listing,
                comment=comment
            )

    comments = Comment.objects.filter(listing=listing)

    watching = WatchList.objects.filter(
        user=user,
        listing=listing,
        watching=True
    ).exists()

    # Find the highest bid if the auction is closed.
    highest_bid = None
    winner = None

    if listing.sold:
        highest_bid = Bid.objects.filter(
            listing=listing
        ).order_by("-price").first()

        if highest_bid:
            winner = highest_bid.user

    is_winner = (
        listing.sold
        and winner is not None
        and winner.id == user.id
    )

    return render(request, "auctions/listing.html", {
        "listing": listing,
        "category": category,
        "comments": comments,
        "watching": watching,
        "is_owner": is_owner,
        "highest_bid": highest_bid,
        "winner": winner,
        "is_winner": is_winner
    })
@login_required
def remove_watchlist(request, listing_id):
    info = listing_info(request, listing_id)
    listing, user, is_owner, category, comments, watch = info[0], info[1], info[2], info[3], info[4], info[5]
    watch.watching = False
    watch.save()

    return render(request, "auctions/listing.html", {
        "listing": listing,
        "category": category,
        "comments": comments, 
        "watching": WatchList.objects.get(user = user, listing = listing).watching, 
        "is_owner": is_owner
    })

@login_required
def add_watchlist(request, listing_id):
    info = listing_info(request, listing_id)
    listing, user, is_owner, category, comments = info[0], info[1], info[2], info[3], info[4]
    watch = WatchList.objects.filter(user = user, listing = listing)
    if watch:
        watch = WatchList.objects.get(user = user, listing = listing)
        watch.watching = True
        watch.save()
    else:
        WatchList.objects.create(user = user, listing = listing, watching = True)

    return render(request, "auctions/listing.html", {
        "listing": listing,
        "category": category,
        "comments": comments, 
        "watching": WatchList.objects.get(user = user, listing = listing).watching, 
        "is_owner": is_owner
    })

@login_required
def bidding(request, listing_id):
    info = listing_info(request, listing_id)
    listing, user, is_owner, category, comments, watch = info[0], info[1], info[2], info[3], info[4], info[5]
    if request.method == "POST":
        bid = request.POST["bid"]
        listing.price = float(bid)
        listing.save()
        Bid.objects.create(user = user, price = bid, listing = listing)

    return render(request, "auctions/listing.html", {
        "listing": listing,
        "category": category,
        "comments": comments, 
        "watching": watch, 
        "is_owner": is_owner
    })

@login_required
def close_bidding(request, listing_id):
    info = listing_info(request, listing_id)

    listing = info[0]
    is_owner = info[2]

    # Only the owner can close the auction.
    if not is_owner:
        return redirect("index")

    # Do not close an already closed auction again.
    if not listing.sold:
        listing.sold = True
        listing.save()

    # Go to the listing page where everyone can see the winner.
    return redirect("listing", listing_id=listing.id)

@login_required
def watchlist(request, user_id):
    listing_ids = WatchList.objects.filter(user = request.user, watching=True).values('listing')
    listing = Listing.objects.filter(id__in = listing_ids)
    return render(request, "auctions/watchlist.html", {
        "listings": listing
    })

def category(request):
    listings = None
    selected_category = None

    if request.method == "POST":
        category_id = request.POST.get("categories")

        if category_id:
            selected_category = Category.objects.filter(
                id=category_id
            ).first()

            if selected_category:
                listings = Listing.objects.filter(
                    category=selected_category,
                    sold=False
                )

    return render(request, "auctions/categories.html", {
        "categories": Category.objects.all(),
        "category": selected_category.category if selected_category else "",
        "listings": listings
    })