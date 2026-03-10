const express = require("express");
const app = express();

app.use(express.static("public"));

app.get("/api/market", (req, res) => {
  res.json({
    success: true,
    data: [
      {
        crop: "Rice",
        current_price: 3200,
        min_price: 3000,
        max_price: 3500,
        trend: "UP"
      },
      {
        crop: "Wheat",
        current_price: 2500,
        min_price: 2300,
        max_price: 2600,
        trend: "DOWN"
      }
    ]
  });
});

app.listen(3000, () => {
  console.log("Server running at http://localhost:3000");
});