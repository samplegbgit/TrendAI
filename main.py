from data_manager import add_value
from analytics import trend_graph, predict_next, growth_check

while True:

    print("\n TrendAI")

    print("1 Add Value")
    print("2 Show Trend Graph")
    print("3 Predict Next Value")
    print("4 Check Growth")
    print("5 Exit")

    choice = input("Choose: ")

    if choice == "1":

        value = float(input("Enter value: "))
        add_value(value)

    elif choice == "2":

        trend_graph()

    elif choice == "3":

        predict_next()

    elif choice == "4":

        growth_check()

    elif choice == "5":

        break