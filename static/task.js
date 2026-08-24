function is_delete(a){
    console.log(a)
    fetch("is_delete?task_id="+a,{
         method:'delete'
    }).then(res=>res.json())
    .then(r=>{
        if (r.status=="ok"){
             window.location.reload()
        }
        else{
            alert("something went wrong")
        }
       
    })
}

function is_mark(a){
    console.log(a)
    fetch("is_put?task_id="+a,{
        method:'put'

    }).then(res=>res.json())
    .then(r=>{
        if(r.status=="ok"){
            //window.location.reload()
        }
        else{
            alert("something went wrong")
        }
    })
}
