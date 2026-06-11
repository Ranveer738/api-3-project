import requests
from datetime import datetime 

def start_tech():
    viewed_history = []
    
    print("==================================")
    print("Multi-Category Fact Retrieval")
    print("Categories: general, technology, history, science")
    print("Commands: [h]=History, [s]=Save, [q]=Exit")
    
    while True:
        cm = input("\nEnter category name or command: ").strip().lower()

        if cm == 'q':
            print("Closing Terminal.Goodbye!")
            break
        elif cm == 'h':
            print("\n -- Session History--")
            if not viewed_history:
                print("No facts in history yet")
            else:
                for idx, item in enumerate(viewed_history):
                    print(f"[{idx+1}] {item}")
                    print("-"*23)
        elif cm == 's':
            if not viewed_history:
                print("History is empty.nothing to save")
            else:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                with open("Tech_facts.txt", "a", encoding="utf-8") as file:
                    file.write(f"=== Session Archive: {timestamp} ==\n")
                    for item in viewed_history:
                        file.write(f"- {item}\n")
                print("History Saved")
        else:
            try:
                if cm == "general" or cm == "":
                    url = "https://uselessfacts.jsph.pl/random.json?language=en"
                elif cm == "technology":
                    url = "https://uselessfacts.jsph.pl/category/Technology.json?language=en"
                elif cm == "history":
                    url = "https://uselessfacts.jsph.pl/category/History.json?language=en"
                elif cm == "science":
                    url = "https://uselessfacts.jsph.pl/category/Science.json?language=en"
                else:
                    print("Invalid category or command.")
                    continue
                
                response = requests.get(url, timeout=10)
                
                if response.status_code == 200:
                    fact_data = response.json()
                    fact_text = fact_data["text"]
                    print(f"Fact---> {fact_text}")
                    
                    if fact_text not in viewed_history:
                        viewed_history.append(fact_text)
                else:
                    print("Failed. Status code error.")
            except Exception:
                print("Connection timeout or error")

if __name__ == "__main__":
    start_tech()