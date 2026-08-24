
let display=document.getElementById('enter')
let numbers=document.querySelectorAll('.number')
let backspace=document.getElementById('backspace')
let clear=document.getElementById('all-clear')
let addition=document.getElementById('addition')
let is_equal=document.getElementById('equal')
let substract=document.getElementById('substract')
let percent=document.getElementById('percent')
let divide=document.getElementById('divide')
let multiply=document.getElementById('multiply')
let float=document.getElementById('point')
numbers.forEach(function(button){
    button.addEventListener('click',function(){
        display.value=display.value+button.textContent

    })
})
backspace.addEventListener('click',function(){
    display.value=display.value.slice(0,-1)
})
clear.addEventListener('click',function(){
    display.value=''
})
addition.addEventListener('click',function(){
    display.value=display.value+addition.textContent
})
substract.addEventListener('click',function(){
    display.value=display.value+substract.textContent
})
percent.addEventListener('click',function(){
    display.value=display.value+percent.textContent
})
divide.addEventListener('click',function(){
    display.value=display.value+divide.textContent
})
multiply.addEventListener('click',function(){
    display.value=display.value+multiply.textContent
})
float.addEventListener('click',function(){
    display.value=display.value+float.textContent
})
is_equal.addEventListener('click', function(){
    display.value = eval(display.value)
})
