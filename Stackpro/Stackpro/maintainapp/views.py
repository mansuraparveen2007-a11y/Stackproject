from django.shortcuts import render,redirect
from pymongo import MongoClient
from bson.objectid import ObjectId
client = MongoClient('mongodb://localhost:27017/')
db = client["shopdb"]
collection = db["products"]
def add_product(request):
    if request.method == "POST":
        data={
            "name":request.POST["name"],
            "price":request.POST["price"],
            "quantity":request.POST["quantity"]
        }
        collection.insert_one(data)
        return redirect("show_products")
    return render(request,"add.html")
def show_products(request):
    products=list(collection.find())
    for p in products:
        p["id"]=str(p["_id"])
    return render(request,"show.html",{"products":products})
def update_product(request,id):
    product=collection.find_one({"_id":ObjectId(id)})
    if request.method == "POST":
        new_data={
            "name":request.POST["name"],
            "price":request.POST["price"],
            "quantity":request.POST["quantity"]
        }
        collection.update_one({"_id":ObjectId(id)},{"$set":new_data})
        return redirect("show_products")
    return render(request,"update.html",{"product":product})


def delete_product(request,id):
    collection.delete_one({"_id":ObjectId(id)})
    return redirect("show_products")