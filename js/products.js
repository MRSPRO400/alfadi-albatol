function toggleFav(id){

fetch("/favorite/" + id, {
    method: "POST"
})
.then(res => res.json())
.then(() => {
    loadCount(id);
});

}

function loadCount(id){

fetch("/favorites/count/" + id)
.then(res => res.json())
.then(data => {

    const el = document.getElementById("count-" + id);
    if(el){
        el.innerText = data.count + " ❤️";
    }

});

}

// تشغيل بعد تحميل الصفحة
window.onload = function(){
    if(typeof productIds !== "undefined"){
        productIds.forEach(id => loadCount(id));
    }
};