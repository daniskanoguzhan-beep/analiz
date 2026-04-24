import requests
from bs4 import BeautifulSoup
import tkinter as tk
from tkinter import messagebox
import logging
import pyperclip

# Set up logging
logging.basicConfig(filename='sports_analysis.log', level=logging.INFO, format='%(asctime)s:%(levelname)s:%(message)s')

class NowgoalAnalyzer:
    def __init__(self, master):
        self.master = master
        self.master.title('Nowgoal Sports Analyzer')
        self.create_widgets()
        self.history = []

    def create_widgets(self):
        self.label = tk.Label(self.master, text='Enter Match URL:')
        self.label.pack()
        self.url_entry = tk.Entry(self.master, width=50)
        self.url_entry.pack()
        self.paste_button = tk.Button(self.master, text='Paste from Clipboard', command=self.paste_from_clipboard)
        self.paste_button.pack()
        self.analyze_button = tk.Button(self.master, text='Analyze', command=self.analyze_data)
        self.analyze_button.pack()
        self.result_text = tk.Text(self.master, height=20, width=80)
        self.result_text.pack()

    def paste_from_clipboard(self):
        try:
            self.url_entry.delete(0, tk.END)
            self.url_entry.insert(0, pyperclip.paste())
        except Exception as e:
            logging.error('Error pasting from clipboard: {}'.format(e))
            messagebox.showerror('Error', 'Unable to paste from clipboard')

    def analyze_data(self):
        url = self.url_entry.get()
        if url:
            try:
                # Fetch and parse data
                self.fetch_and_parse_data(url)
            except Exception as e:
                logging.error('Error analyzing data: {}'.format(e))
                messagebox.showerror('Error', 'Data analysis failed')
        else:
            messagebox.showwarning('Input Error', 'Please enter a match URL')

    def fetch_and_parse_data(self, url):
        response = requests.get(url)
        if response.status_code != 200:
            logging.error('Failed to fetch data from Nowgoal26')
            messagebox.showerror('Error', 'Failed to retrieve data')
            return
        soup = BeautifulSoup(response.content, 'html.parser')
        # Parsing logic goes here...
        # Example of calculating and displaying statistics
        self.calculate_statistics(soup)

    def calculate_statistics(self, soup):
        # Perform calculations and gather results
        # This function should analyze the soup object and generate statistics
        stats = 'Statistics results...
'
        self.result_text.insert(tk.END, stats)
        self.save_history(stats)

    def save_history(self, data):
        self.history.append(data)
        with open('match_history.txt', 'a') as f:
            f.write(data + '\n')

if __name__ == '__main__':
    root = tk.Tk()
    app = NowgoalAnalyzer(root)
    root.mainloop()