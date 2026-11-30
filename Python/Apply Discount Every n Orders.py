# https://leetcode.com/problems/apply-discount-every-n-orders/

# Example 1:
# Input
# ["Cashier","getBill","getBill","getBill","getBill","getBill","getBill","getBill"]
# [[3,50,[1,2,3,4,5,6,7],[100,200,300,400,300,200,100]],[[1,2],[1,2]],[[3,7],[10,10]],[[1,2,3,4,5,6,7],[1,1,1,1,1,1,1]],[[4],[10]],[[7,3],[10,10]],[[7,5,3,1,6,4,2],[10,10,10,9,9,9,7]],[[2,3,5],[5,3,2]]]
# Output
# [null,500.0,4000.0,800.0,4000.0,4000.0,7350.0,2500.0]
# Explanation
# Cashier cashier = new Cashier(3,50,[1,2,3,4,5,6,7],[100,200,300,400,300,200,100]);
# cashier.getBill([1,2],[1,2]);                        // return 500.0. 1st customer, no discount.
#                                                      // bill = 1 * 100 + 2 * 200 = 500.
# cashier.getBill([3,7],[10,10]);                      // return 4000.0. 2nd customer, no discount.
#                                                      // bill = 10 * 300 + 10 * 100 = 4000.
# cashier.getBill([1,2,3,4,5,6,7],[1,1,1,1,1,1,1]);    // return 800.0. 3rd customer, 50% discount.
#                                                      // Original bill = 1600
#                                                      // Actual bill = 1600 * ((100 - 50) / 100) = 800.
# cashier.getBill([4],[10]);                           // return 4000.0. 4th customer, no discount.
# cashier.getBill([7,3],[10,10]);                      // return 4000.0. 5th customer, no discount.
# cashier.getBill([7,5,3,1,6,4,2],[10,10,10,9,9,9,7]); // return 7350.0. 6th customer, 50% discount.
#                                                      // Original bill = 14700, but with
#                                                      // Actual bill = 14700 * ((100 - 50) / 100) = 7350.
# cashier.getBill([2,3,5],[5,3,2]);                    // return 2500.0.  7th customer, no discount.

class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        # Store the number of customers after which the discount is applied
        # and the discount percentage
        self.n, self.discount = n, discount

        # Create a dictionary mapping each product ID to its price
        self.price = dict(zip(products, prices))

        # Track the number of customers served so far
        self.customers = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        # Increment the customer counter for each transaction
        self.customers += 1

        # Calculate the total bill by multiplying each product's price
        # with its corresponding quantity
        bill = sum(self.price[p] * a for p, a in zip(product, amount))

        # Apply the discount to every nth customer
        if self.customers % self.n == 0:
            bill = bill * (100 - self.discount) / 100

        # Return the final bill amount
        return bill