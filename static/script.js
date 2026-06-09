function sendMessage(){

let name=document.getElementById("name").value;
let email=document.getElementById("email").value;
let message=document.getElementById("message").value;

fetch('/contact',{
method:'POST',
headers:{
'Content-Type':'application/json'
},
body:JSON.stringify({
name:name,
email:email,
message:message
})
})
.then(response=>response.json())
.then(data=>{
document.getElementById("result").innerText=data.message;
});
}