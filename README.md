
# 🔥 firecrawl-demo

### **An intelligent LangChain-based agent that connects to an MCP server and uses Firecrawl tools to crawl, scrape, and analyze websites in real time.**

----------

## 🚀 Features

-   🧩 **Combines LangChain with MCP (Model Context Protocol)**
    
-   🧠 **Uses the GPT-5-nano model via OpenAI API**
    
-   🌐 **Integrates with Firecrawl MCP for website crawling and data extraction**
    
-   💬 **Includes an interactive CLI to chat directly with the agent**
    

----------

## 🧱 Project Structure

`firecrawl-demo/

	 ├── simple-agent/
	 │   ├── .env │   ├── main.py
	 │   ├── pyproject.toml
	 │   ├── requirements.txt
	 │   ├── README.md
	 │   └── .venv/
	 ├── uv.lock
	 └── .gitignore` 

----------

## ⚙️ Setup Instructions

### 1️⃣ **Clone the repository**

`git clone https://github.com/nSella10/firecrawl-demo.git cd firecrawl-demo/simple-agent` 

### 2️⃣ **Create a virtual environment and install dependencies using uv**

`uv venv`

`.venv\Scripts\activate # On Windows uv sync` 

### 3️⃣ **Create a `.env` file**

`OPENAI_API_KEY=your_openai_api_key`
`FIRECRAWL_API_KEY=your_firecrawl_api_key` 

### 4️⃣ **Make sure Node.js is installed (required for npx/firecrawl)**

`node -v`

`npx -v` 

### 5️⃣ **Run the agent**

`uv run main.py` 

----------

## 💬 Example Interaction

`PS C:\Users\Noam\firecrawl-demo\simple-agent> uv run main.py`

Available Tools:
firecrawl_scrape, firecrawl_map, firecrawl_search, firecrawl_crawl,
firecrawl_check_crawl_status, firecrawl_extract
------------------------------------------------------------

You: give me top 5 best headphones on amazon` 

**Agent:**  
Here are the current **top 5 best-selling headphones** on Amazon (US):

1.  🎧 **Apple EarPods Headphones with USB-C Plug**  
    🔗 [View on Amazon](https://www.amazon.com/Apple-EarPods-Headphones-Built-Control/dp/B0DCH8VDXF)
    
2.  🎧 **Apple AirPods 4 Wireless Earbuds (USB-C Charging Case)**  
    🔗 [View on Amazon](https://www.amazon.com/Apple-Bluetooth-Headphones-Personalized-Effortless/dp/B0DGHMNQ5Z)
    
3.  🎧 **Apple AirPods Pro 3 – Active Noise Cancellation**  
    🔗 [View on Amazon](https://www.amazon.com/Apple-Cancellation-Translation-Headphones-High-Fidelity/dp/B0FQFB8FMG)
    
4.  🎧 **Apple AirPods Pro 2 – Transparency Mode, USB-C**  
    🔗 [View on Amazon](https://www.amazon.com/Apple-Cancellation-Transparency-Personalized-High-Fidelity/dp/B0D1XD1ZV3)
    
5.  🎧 **JBL Tune 510BT – Bluetooth headphones, 40h battery**  
    🔗 [View on Amazon](https://www.amazon.com/JBL-Tune-510BT-Ear-Headphones/dp/B08WM3LMJF)
    

----------

### 📝 Notes

-   📊 Rankings are based on Amazon’s _Best Sellers in Headphones & Earbuds_
    
-   🌍 Results may vary by region and time
    
-   💡 The agent can also fetch **specific recommendations** (e.g. top-rated, ANC, budget-friendly, etc.)
    

🛑 **To exit:** type `quit`

----------

## 🧠 Technologies Used

-   🪄 **LangChain**
    
-   ⚙️ **MCP Protocol**
    
-   🌍 **Firecrawl API**
    
-   🤖 **OpenAI GPT-5**
    
-   ⏱️ **Python Asyncio**
    
-   🚀 **UV package manager**
    

----------

## 👨‍💻 Author

Developed by **Noam Sella**  
🔗 [GitHub: @nSella10](https://github.com/nSella10)
