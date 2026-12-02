
const express = require("express");

const app = express();
const PORT = 3000;

app.use(express.json());

// Synthetic orders database
const orders = {
    A104: {
        order_id: "A104",
        status: "shipped",
        delivery_estimate: "2026-12-05"
    },

    A205: {
        order_id: "A205",
        status: "delivered",
        delivery_estimate: null
    },

    A306: {
        order_id: "A306",
        status: "processing",
        delivery_estimate: null
    },

    // Exercise 4: New synthetic order
    A407: {
        order_id: "A407",
        status: "processing",
        delivery_estimate: null
    }
};

// Health check
app.get("/", (req, res) => {
    res.json({
        message: "Customer Support API is running"
    });
});

// Get order by ID
app.get("/orders/:order_id", (req, res) => {
    const orderId = req.params.order_id;

    const order = orders[orderId];

    if (!order) {
        return res.status(404).json({
            error: "Order not found",
            order_id: orderId
        });
    }

    console.log(`GET /orders/${orderId}`);

    res.json(order);
});

// Exercise 5: Update an order status
app.patch("/orders/:order_id", (req, res) => {
    const orderId = req.params.order_id;
    const { status, delivery_estimate } = req.body;

    const order = orders[orderId];

    if (!order) {
        return res.status(404).json({
            error: "Order not found"
        });
    }

    if (typeof status !== "string" || !status.trim()) {
        return res.status(400).json({
            error: "A valid status is required"
        });
    }

    order.status = status;

    if (Object.hasOwn(req.body, "delivery_estimate")) {
        order.delivery_estimate = delivery_estimate;
    }

    console.log(`Updated order ${orderId}: ${status}`);

    res.json({
        message: "Order updated successfully",
        order
    });
});

app.listen(PORT, () => {
    console.log(`Express API running at http://localhost:${PORT}`);
});