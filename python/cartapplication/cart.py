cart = []
save_cart = []
database = ["shirt","denim","tshirt","shorts"]
def add_to_cart(product_name):
    if product_name not in database:
        print("Product is not available")
        return
    cart.append(product_name)
    print(product_name + "added to cart")

def remove_from_cart(product_name):
    if product_name not in cart:
       print("Product Not In Cart")
       return
    
    cart.remove(product_name)
    print(product_name + "removed from cart")

def saveForLater(product_name):
    if product_name not in cart:
        print("product not in cart")
        return
    cart.remove(product_name)
    save_cart.append(product_name)
    print(product_name + "saved for later")

def cart_view():
    print("Below are your cart items: ")
    print(cart)