let num1=document.getElementById('first_num')
let num2=document.getElementById('second_num')
let num3=document.getElementById('output')
function number(){
    n1=parseFloat(num1.value)
    n2= parseFloat(num2.value)
    num3.value=n1+n2

}

let button=document.getElementById('btn')
button.onclick=number