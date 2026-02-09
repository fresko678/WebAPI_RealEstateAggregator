from django.shortcuts import render, redirect, get_object_or_404
from .models import Listing
from .scraper import run_scraper, delete_all
from .forms import ListingForm
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator

def dashboard(request):
    if request.method == "POST":
        if "run_parser" in request.POST:
            run_scraper()
            return redirect("dashboard")
        if "delete_all" in request.POST:
            delete_all()
            return redirect("dashboard")

    listings = Listing.objects.all().order_by("-created_at")
    paginator = Paginator(listings, 9)

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, "listings/dashboard.html", {"listings": listings, "page_obj": page_obj})

def create_listing(request):
    form = ListingForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("dashboard")

    return render(request, "listings/form.html", {
        "form": form,
        "title": "Add Listing"
    })

def update_listing(request, id):
    listing = get_object_or_404(Listing, id=id)
    form = ListingForm(request.POST or None, instance=listing)

    if form.is_valid():
        form.save()
        return redirect("dashboard")

    return render(request, "listings/form.html", {
        "form": form,
        "title": "Edit Listing",
        "listing": listing
    })

@require_POST
def delete_listing(request, id):
    listing = get_object_or_404(Listing, id=id)
    listing.delete()
    return redirect("dashboard")

def listing_detail(request, id):
    listing = get_object_or_404(Listing, id=id)

    return render(request, "listings/detail.html", {
        "listing": listing
    })