# Optimizing Capacity Expansions in Swedish Hydropower

This project contains an optimization model for hydropower capacity expansion in Sweden’s nine largest hydropower-producing rivers. The model allows users to specify a desired total expansion in discharge capacity for each river(in cubic meters per second, m³/s), and it identifies the optimal locations to implement that expansion.

---

## 🔍 Background

This repository builds upon the original hydropower optimization model developed by **Ek Fälth, H.**, adding functionality for automated selection of optimal expansion sites given a target increase in discharge.

The key extension in this version of the model is the ability to optimize **where** to expand hydropower capacity, rather than manually defining specific sites. The user provides a total desired increase in discharge [m³/s] for each river, and the model distributes this expansion across the river to optimize the revenue. 

- **Original Model GitHub:** https://github.com/hannaekfalth/Rivermodel-Public 
- **Original Model Description:** https://doi.org/10.1016/j.rser.2023.113406
- **Summary of Modifications:** See `Optimizing adding capacity.pdf` in this repository for a brief explanation of changes and new functionality.

---

## 📁 Data

Due to confidentiality, the input data required to run the model is **not included in this repository**.

