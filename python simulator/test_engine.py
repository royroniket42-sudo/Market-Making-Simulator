# Import the compiled C++ module
import engine 

# 1. Initialize the C++ Limit Order Book
lob = engine.LimitOrderBook()

# 2. Create some orders using the C++ Order struct and Side Enum
# Parameters: id, side, price, quantity
order1 = engine.Order(1, engine.Side.BUY, 100.50, 10)
order2 = engine.Order(2, engine.Side.BUY, 100.25, 5)
order3 = engine.Order(3, engine.Side.SELL, 101.00, 20)

# 3. Add them to the Limit Order Book
lob.addLimitOrder(order1)
lob.addLimitOrder(order2)
lob.addLimitOrder(order3)

# 4. Print the top of the book (Executes C++ std::cout)
print("Current Order Book Status:")
lob.printTop()