function addToWishlist(name, price, image){

let wishlist = JSON.parse(localStorage.getItem("wishlist")) || [];

let exists = wishlist.find(item => item.name === name);

if(exists){
    alert("الموجود بالفعل في المفضلة");
    return;
}

wishlist.push({
    name,
    price,
    image
});

localStorage.setItem("wishlist", JSON.stringify(wishlist));

alert("تمت الإضافة للمفضلة ❤️");
}


function removeFromWishlist(name){

let wishlist = JSON.parse(localStorage.getItem("wishlist")) || [];

wishlist = wishlist.filter(item => item.name !== name);

localStorage.setItem("wishlist", JSON.stringify(wishlist));

loadWishlist();
}