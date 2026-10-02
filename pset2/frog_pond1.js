let numFrogs = prompt("How many frogs are about to jump in?");
const maxFrogCapacity = 15;
let isPondOverCapacity = numFrogs > maxFrogCapacity;
let massageToPrint = isPondOverCapacity ? "It's too crowded" : "Come on in!"
print(massageToPrint);