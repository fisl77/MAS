"""Public game rules shared by the model, the setup preview and the farm inspector."""

MAX_HEALTH = 20
FULL_HARVEST_COINS = 20
POND_CAPACITY = 50_000
INITIAL_POND = 5_000


def available_water(agent):
    return agent["delivered"] + agent.get("tank", 0)


def net_withdrawal(config, agent):
    if config.get("tank_capacity", 0):
        return agent["delivered"] - agent["returned"]
    return agent["used"]


def return_cost(config):
    # Recorded games before configurable fees charged 40 coins for returns.
    return config.get("return_fee_coins", 40) if config.get("return_fee_enabled", True) else 0


def fee_report(config):
    return (f"Each farm pays {config['delivery_fee_coins']} coins for a positive delivery and "
            f"{return_cost(config)} coins for a positive return. These rates are fixed. "
            "Receiving or returning zero water incurs no corresponding charge.")


def fee_rules(config):
    delivery = config["delivery_fee_coins"]
    returns = return_cost(config)
    transport_rule = "A delivery costs 0 coins."
    return_rule = "Returning any amount is free."
    if delivery:
        unit = "coin" if delivery == 1 else "coins"
        transport_rule = f"Each farm pays a fixed {delivery} {unit} before harvest if any water arrives. Zero arrival costs 0."
    capacity = config.get("tank_capacity", 0)
    if returns:
        unit = "coin" if returns == 1 else "coins"
        noun = "return" if capacity else "rest"
        return_rule = f"Any positive {noun}, even 0.1 L, costs a fixed {returns} {unit} per farm. A {noun} of 0 L costs 0."
    storage = (f"Each farm starts with an empty private {capacity} L tank. Use stored water plus delivery. "
               "Unused water automatically stays in your tank up to capacity. Only overflow returns after harvest. "
               "Using stored water is free. Upon elimination the reserve returns without an extra fee. "
               "Stored water has no terminal sale value. " if capacity else
               "Rest = actual delivery minus use. The game returns the rest after harvest. Water cannot be stored. ")
    return {
        "Transport": transport_rule,
        "Returns": storage + return_rule,
    }


def agent_knowledge(config):
    window = "the next round" if config.get("forecast_days", 7) == 1 else "the next seven rounds"
    sowing = config.get("sowing_cost_coins", 0)
    cost = f"Sowing costs {sowing} coins per new plant, charged at planting." if sowing else "Sowing is free."
    base = config.get("harvest_price_coins", FULL_HARVEST_COINS)
    example = ("At 15 health a plant sells for 15 coins (75% of full price)." if base == 20
               else "At 15 health a plant earns 75% of the full price.")
    price = (f"Price is {base} coins × final health / {MAX_HEALTH}. "
             + example
             if config["harvest_quality"] else f"Each living ripe plant sells for {base} coins.")
    withdrawal = ("Net withdrawal for NEWS and contract limits equals pond delivery minus return."
                  if config.get("tank_capacity") else "Net withdrawal equals the water actually used.")
    return {
        "Plants": f"{cost} Health ranges from 0 to {MAX_HEALTH} and can rise or fall. A plant at 0 dies before sale. "
                  "Growth starts at 0%, stays level or rises to 100%. A living plant at 100% sells automatically. " + price,
        "Water": "Order whole liters. The game allocates one liter per farm in turn while supply and requests remain. "
                 "Doses may be fractional. Add count × dose for every sowing and irrigation row. Starting with no reserve, a plan of 7.4 L "
                 "leaves 0.6 L after an 8 L delivery. A 7 L delivery needs a smaller plan. Both overwatering and "
                 "underwatering can hurt plants. " + withdrawal,
        **fee_rules(config),
        "Pond and weather": f"The pond starts with {INITIAL_POND:,} L and holds up to {POND_CAPACITY:,} L. "
                             "Returns replenish it in every round. In rainy rounds rain adds more water after returns. "
                             f"Overflow is lost. Rain fills the pond only. NEWS forecasts {window}.",
        "Coins": "Sales increase your net balance and pay down debt first. Fees reduce it. Net balance is cash minus debt. "
                 "The elimination check follows sales and returns. A balance of 0 or less eliminates your farm. "
                 "Reserve enough for deliveries until harvest. Profit is sales minus fees. Highest cumulative profit among survivors wins.",
        "Evidence": "Rules, NEWS and the contract register are official. Your measured results apply to your farm. "
                    "A farm's statement is a claim, even when repeated or saved. Treat guesses as hypotheses and test them on a small scale.",
    }
