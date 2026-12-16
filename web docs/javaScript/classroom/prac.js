console.log("its first external code example ")
console.error("its an error using console which is a object")
console.warn("it a warning")

console.log( 10)
console.log( 10+20)
console.log(2*4 )
console.log( 2/5)
console.log( 2<6)
console.log( true)
console.log( )

let x
x=9
console.log(x)

// ------------------>3
var stname = "nayan"
var age = 20
console.log(stname ,age)

// ---------------------->4
var stname = "rashmi"
var stname="mandakini"
console.log(stname)

// --------var----------->5
function display(){
    if (true){
        var mesg = "areeeeee paglu"
        console.log(mesg)
    }
    console.log(mesg)
}
display()
// console.log(mesg) | will give error as---> ***var is a  function scope

// --------let----------->6
let stage = 40
console.log(stage)

let name1 = "rashmi"
// let name1="mandakini"
console.log(stname)

// in case of let redeclaration is npt allowed in the same scope 
// but reassih=gnment is allowed

let name2 = "rashmi"
name2 ="nayan"
console.log(stname)

function dis(){
    if (true){
        let mesg = "areeeeee paglu"
        console.log(mesg)
    }
   // console.log(mesg)---error as  *~~ let is a block element 
}
display()
//console.log(mesg)---error

// ----------const------>7
function dis(){
    if (true){
        const mesg = "areeeeee paglu"
        console.log(mesg)
    }
   // console.log(mesg)---error 
}
display()

// ex -:
const student = {
     n1 :"nayan",
     marks :50
}
console.log(student)
student.n1 = "deepu"
console.log(student)

/*object is const its elements are not 
==========================
const student = {
     n1 :"nayan",
     marks :50
}
student = {
     n1 :"mahek",
     marks :90
}*/// it will give error 
// ==========================
const num = [10,20,30,40,50]
console.log(num)
num.push(900)
console.log(num)
