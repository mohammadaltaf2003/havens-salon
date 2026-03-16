/* IMAGE SLIDER */

let index=0;

showSlides();

function showSlides(){

let slides=document.getElementsByClassName("slide");

for(let i=0;i<slides.length;i++){
slides[i].style.display="none";
}

index++;

if(index>slides.length){
index=1;
}

slides[index-1].style.display="block";

setTimeout(showSlides,3000);

}

/* BOOKING */

function bookAppointment(){

let name=document.getElementById("name").value;
let phone=document.getElementById("phone").value;
let date=document.getElementById("date").value;
let time=document.getElementById("time").value;

if(name==""||phone==""||date==""||time==""){
alert("Please fill all details");
return;
}

let message=`Havens Salon Booking

Name:${name}
Phone:${phone}
Date:${date}
Time:${time}`;

let url="https://wa.me/919876543210?text="+encodeURIComponent(message);

window.open(url);

}

/* SCROLL TOP BUTTON */

let mybutton=document.getElementById("topBtn");

window.onscroll=function(){

if(document.body.scrollTop>200||document.documentElement.scrollTop>200){
mybutton.style.display="block";
}else{
mybutton.style.display="none";
}

};

function topFunction(){
document.body.scrollTop=0;
document.documentElement.scrollTop=0;
}