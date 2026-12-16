// --------------primitive------------->1
console.log("------------primitive------------->1")
let a = 10 
let b = a
b = 20 
console.log("value of a is ",a)
console.log("value of b is ",b)

// -------------- non primitive------------->2
console.log("---------- non primitive----------")
let s1 = {name:"mandu"}
let s2 = s1
s2.name = "Nandu"
console.log(s1,name)
console.log(s2.name)

// ------------numbers------>3
let a1 = 10 
let b1 = 2.009
let c1 = -3445



// ex 2:>
console.log("-----------numbers------>")
let a2 = "hello"/2  // or "hello"*2
    console.log(a2)
    console.log(typeof a2)
    console.log(Number.isNaN(a2))

a3 = Number("20")
     console.log(a3)

b2 = Number("dipu")
    console.log(b2) //NaN
    console.log(typeof b2)

c2 = Number("")
    console.log(c2)
//-----------------NaN
console.log(0/0)
console.log(Math.sqrt(-1)) //NaN
console("---------------number methods ----------")
console.log(Number.isInteger(23))

console.log(Number.isFinite(34))
console.log(Number.isFinite(Infinity))
let name = "mandakini"
let city = "indore"
let msg = `name is ${name} and city is ${city}`
console.log(msg)

let x = string(5)
console.log(x)
console.log(typeof x)


let x1 = string(undefined)
console.log(x1)
console.log(typeof x1)



console.log()
console.log()