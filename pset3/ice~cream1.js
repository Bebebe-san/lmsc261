const priceOfIceCream = 5;
let paymantRecieved = prompt("How much money do you have?");
let isPaymentEnough = paymantRecieved >= priceOfIceCream;
if (isPaymentEnough) {
    print("Thanks! Enjoy the IceCream!");
    print("change" + (paymantRecieved - priceOfIceCream))
} else {
    preint("Not Enough Cash");
} 