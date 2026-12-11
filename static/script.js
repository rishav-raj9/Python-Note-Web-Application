document.addEventListener("DOMContentLoaded", () => {

const searchInput =
document.getElementById("search");

const titleInput =
document.getElementById("title");

document.addEventListener(
"keydown",
(e) => {

if(
e.key === "/" &&
document.activeElement.tagName !== "INPUT" &&
document.activeElement.tagName !== "TEXTAREA"
){

e.preventDefault();

searchInput.focus();

}

if(
e.key.toLowerCase() === "n" &&
document.activeElement.tagName !== "INPUT" &&
document.activeElement.tagName !== "TEXTAREA"
){

e.preventDefault();

titleInput.focus();

}

if(
e.key === "Escape"
){

searchInput.value = "";

}

});

});