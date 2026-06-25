import streamlit as st
import plotly.graph_objects as go
import time
import random

# Import the C++ Engine!
try:
    import engine
except ImportError:
    st.error("Could not import the C++ engine. Ensure you are in the correct virtual environment.")
    st.stop()

from environment import MarketEnvironment
from agent import MarketMakerAS

st.set_page_config(layout="wide", page_title="Market Making Simulator")
st.title("Avellaneda-Stoikov Market Making Simulator")
st.markdown("Powered by a C++ Limit Order Book Backend")

# --- Sidebar Parameters ---
st.sidebar.header("Simulation Parameters")
gamma = st.sidebar.slider("Risk Aversion (Gamma)", 0.01, 1.0, 0.1)
sigma = st.sidebar.slider("Volatility (Sigma)", 0.1, 5.0, 2.0)
k = st.sidebar.slider("Order Arrival (k)", 0.5, 5.0, 1.5)

# --- Initialize Objects ---
env = MarketEnvironment(S0=100.0, mu=0.0, sigma=sigma, dt=0.01)
agent = MarketMakerAS(gamma=gamma, sigma=sigma, k=k, T=1.0)

# Initialize the C++ Limit Order Book
lob = engine.LimitOrderBook()
order_id_counter = 1

# --- Placeholders for UI ---
col1, col2 = st.columns(2)
pnl_chart = col1.empty()
inv_chart = col2.empty()

history_pnl = []
history_inv = []
history_time = []

# --- Simulation Loop ---
if st.button("Start Simulation"):
    
    # Create a progress bar
    progress_text = "Running HFT Simulation..."
    my_bar = st.progress(0, text=progress_text)
    
    for t in range(100): 
        current_time = t * 0.01
        
        # 1. Environment generates a new true mid-price (GBM)
        mid_price = env.next_step()
        
        # 2. Agent calculates optimal bid and ask based on inventory
        bid, ask = agent.get_quotes(current_time, mid_price)
        
        # 3. INTEGRATION: Send Agent's quotes to the C++ Order Book
        # Create C++ Order structs
        bid_order = engine.Order(order_id_counter, engine.Side.BUY, bid, 10)
        order_id_counter += 1
        
        ask_order = engine.Order(order_id_counter, engine.Side.SELL, ask, 10)
        order_id_counter += 1
        
        # Push to C++ Memory
        lob.addLimitOrder(bid_order)
        lob.addLimitOrder(ask_order)
        
        # 4. Simulate a market participant taking the agent's quotes
        # (In a V2 of this project, you would write a match() function inside C++ to do this)
        if random.random() > 0.5: 
            agent.update_pnl(ask, "SELL", 1) # Market bought our ask
        else:
            agent.update_pnl(bid, "BUY", 1)  # Market sold to our bid
            
        # 5. Log metrics for plotting
        history_time.append(t)
        history_pnl.append(agent.current_pnl(mid_price))
        history_inv.append(agent.inventory)
        
        # --- Update Plotly Charts ---
        fig_pnl = go.Figure(data=go.Scatter(x=history_time, y=history_pnl, mode='lines', name='PnL', line=dict(color='#00FF00')))
        fig_pnl.update_layout(title="Mark-to-Market PnL", height=350, template="plotly_dark")
        pnl_chart.plotly_chart(fig_pnl, use_container_width=True)
        
        fig_inv = go.Figure(data=go.Scatter(x=history_time, y=history_inv, mode='lines', name='Inventory', line=dict(color='#FFA500')))
        fig_inv.update_layout(title="Agent Inventory Risk", height=350, template="plotly_dark")
        inv_chart.plotly_chart(fig_inv, use_container_width=True)
        
        my_bar.progress((t + 1) / 100, text=progress_text)
        time.sleep(0.05) 
        
    st.success("Simulation Complete! Check your terminal to see the final C++ Order Book state.")
    
    # 6. Prove the C++ integration worked by printing the final LOB state to the VS Code terminal
    print("\n--- FINAL C++ LIMIT ORDER BOOK STATE ---")
    lob.printTop()