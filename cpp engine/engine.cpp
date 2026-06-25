#include <iostream>
#include <map>
#include <queue>
#include <string>
#include <pybind11/pybind11.h> 

namespace py = pybind11;

enum class Side { BUY, SELL };

struct Order {
    int id;
    Side side;
    double price;
    int quantity;
    Order(int id_, Side side_, double price_, int qty_) 
        : id(id_), side(side_), price(price_), quantity(qty_) {}
};

class LimitOrderBook {
private:
    std::map<double, std::queue<Order>> asks;
    std::map<double, std::queue<Order>, std::greater<double>> bids;

public:
    void addLimitOrder(const Order& order) {
        if (order.side == Side::BUY) {
            bids[order.price].push(order);
        } else {
            asks[order.price].push(order);
        }
    }

    void printTop() {
        if (!asks.empty()) {
            std::cout << "Best Ask: " << asks.begin()->first << "\n";
        }
        if (!bids.empty()) {
            std::cout << "Best Bid: " << bids.begin()->first << "\n";
        }
    }
};
PYBIND11_MODULE(engine, m) {
    m.doc() = "C++ Limit Order Book Engine"; 

    // Bind the Side Enum
    py::enum_<Side>(m, "Side")
        .value("BUY", Side::BUY)
        .value("SELL", Side::SELL)
        .export_values();

    py::class_<Order>(m, "Order")
        .def(py::init<int, Side, double, int>())
        .def_readwrite("id", &Order::id)
        .def_readwrite("side", &Order::side)
        .def_readwrite("price", &Order::price)
        .def_readwrite("quantity", &Order::quantity);

    // LimitOrderBook Class
    py::class_<LimitOrderBook>(m, "LimitOrderBook")
        .def(py::init<>()) // Default constructor
        .def("addLimitOrder", &LimitOrderBook::addLimitOrder)
        .def("printTop", &LimitOrderBook::printTop);
}