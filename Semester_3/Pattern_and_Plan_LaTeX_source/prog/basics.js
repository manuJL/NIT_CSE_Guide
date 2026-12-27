class Account {                                  // experiment 5
  #balance = 0;                                  // private field
  constructor(owner) { this.owner = owner; }
  deposit(x) {
    if (x <= 0) throw new Error("amount must be positive");
    this.#balance += x;
    return this.#balance;
  }
}
const a = new Account("Asha");
console.log(a.owner, a.deposit(500));
console.log([3, 8, 5].filter(x => x > 4).map(x => x * 2));   // experiment 4
console.log("5" == 5, "5" === 5);                            // experiment 3
