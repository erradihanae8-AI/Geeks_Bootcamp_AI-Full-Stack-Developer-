
const http = require("http");

const orders = {
  A104: {
    owner: "demo-user-1",
    status: "shipped"
  },
  A205: {
    owner: "demo-user-2",
    status: "processing"
  },
  A407: {
    owner: "demo-user-2",
    status: "processing"
  }
};

// API publique utilisée dans les exercices précédents
const server = http.createServer((req, res) => {
  const url = new URL(req.url, "http://localhost:3000");

  if (req.method === "GET" && url.pathname.startsWith("/orders/")) {
    const orderId = url.pathname.split("/")[2];
    const userId = req.headers["x-user-id"];
    const order = orders[orderId];

    if (!order || order.owner !== userId) {
      res.writeHead(404, { "Content-Type": "application/json" });
      return res.end(JSON.stringify({
        error: "order_unavailable"
      }));
    }

    res.writeHead(200, { "Content-Type": "application/json" });
    return res.end(JSON.stringify({
      order_id: orderId,
      status: order.status
    }));
  }

  res.writeHead(404);
  res.end();
});

// API interne : réservée aux communications entre serveurs
const INTERNAL_SERVICE_TOKEN = process.env.INTERNAL_SERVICE_TOKEN;

const internalServer = http.createServer((req, res) => {
  const url = new URL(req.url, "http://localhost:3001");

  if (req.method === "GET" && url.pathname.startsWith("/internal/orders/")) {

    const serviceToken = req.headers["x-service-token"];

    // Vérification obligatoire du credential interne
    if (!INTERNAL_SERVICE_TOKEN || serviceToken !== INTERNAL_SERVICE_TOKEN) {
      res.writeHead(401, { "Content-Type": "application/json" });
      return res.end(JSON.stringify({
        error: "unauthorized"
      }));
    }

    const orderId = url.pathname.split("/")[3];
    const order = orders[orderId];

    if (!order) {
      res.writeHead(404, { "Content-Type": "application/json" });
      return res.end(JSON.stringify({
        error: "order_not_found"
      }));
    }

    res.writeHead(200, { "Content-Type": "application/json" });
    return res.end(JSON.stringify({
      order_id: orderId,
      status: order.status
    }));
  }

  res.writeHead(404);
  res.end();
});

server.listen(3000, () => {
  console.log("Public Order API running on http://localhost:3000");
});

internalServer.listen(3001, () => {
  console.log("Internal Order API running on http://localhost:3001");
});
