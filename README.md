# Sales dashboard (Streamlit)
1. Install Python and PostgreSQL. Create a database named salesdb in pgAdmin.
2. Put your PostgreSQL password in db.py.
3. In a terminal in this folder:
   python -m pip install -r requirements.txt
   python setup_db.py      (deletes and recreates the tables)
   python -m streamlit run app.py
4. In a second terminal: python simulator.py


## Screenshot
![Sales dashboard](Screenshot1.png)
![Sales dashboard](Screenshot2.png)
