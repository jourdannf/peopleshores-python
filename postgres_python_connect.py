# Note: the module name is psycopg, not psycopg3
import psycopg
import csv
 
# Connect to an existing database
with psycopg.connect("dbname='postgres' user='postgres' host='localhost' password='postgres'") as conn:
 
 # Open a cursor to perform database operations
 with conn.cursor() as cur:
 
    cur.execute("CREATE SCHEMA IF NOT EXISTS symbols")
    
    cur.execute("DROP TABLE IF EXISTS symbols.symbol_data CASCADE")
    cur.execute("""
        CREATE TABLE symbols.symbol_data (
            symbol VARCHAR(4) PRIMARY KEY UNIQUE,
            name varchar(255),
            industry varchar(255)
        )
    """)

    cur.execute("""
    INSERT INTO symbols.symbol_data
        VALUES (
            'WMT', 'Walmart Inc.', 'Discount Stores'
        )
        
    """)

    cur.execute("""
    INSERT INTO symbols.symbol_data 
        VALUES (
            'TSLA', 'Tesla, Inc.', 'Auto Manufacturers'
        )
        
    """)

    cur.execute("""
    INSERT INTO symbols.symbol_data
        VALUES (
            'GE', 'General Electric Company', 'Specialty Industrial Machinery'
        )
        
    """)

    cur.execute("""
    INSERT INTO symbols.symbol_data (symbol, name, industry) 
        VALUES (
            'F', 'Ford Motor Company', 'Auto Manufacturers'
        )
        
    """)

    cur.execute("""
    INSERT INTO symbols.symbol_data (symbol, name, industry) 
        VALUES (
            'CNP', 'CenterPoint Energy, Inc.', 'Utilities-Regulated Electric'
        )
        
    """)
    
    cur.execute("DROP TABLE IF EXISTS symbols.daily_stock_info")
    cur.execute("""
        CREATE TABLE symbols.daily_stock_info (
            date DATE, 
            symbol VARCHAR(4) REFERENCES symbols.symbol_data, 
            high NUMERIC, 
            low NUMERIC, 
            close NUMERIC, 
            volume NUMERIC,
            PRIMARY KEY (date, symbol))
    """)


    
    with open(".\\daily-symbols.csv", newline='') as file:
        
        reader = csv.reader(file, delimiter=',')
        next(reader)

        for row in reader:
            cur.execute("""INSERT INTO symbols.daily_stock_info  VALUES (%s, %s, %s, %s, %s, %s)""",
            tuple(row))


    # cur.execute("""
    #     SELECT COUNT(*) FROM symbols.daily_stock_info
    # """)
    # print("Total number of trading records:", cur.fetchone()[0])
    # print("\n")

    # cur.execute("""
    #     SELECT COUNT(DISTINCT date) FROM symbols.daily_stock_info
        
    # """)

    # print("Amount of trading days:", cur.fetchone()[0])
    # print("\n")

    # cur.execute("""
    #     SELECT sd.name, dsi.date FROM symbols.daily_stock_info as dsi
    #         JOIN symbols.symbol_data as sd ON dsi.symbol = sd.symbol
    #         WHERE volume = (
    #             SELECT MAX(volume) FROM symbols.daily_stock_info
    #                 WHERE dsi.symbol = symbol
    #         )
            
    #         GROUP BY sd.name, dsi.date
    # """)

    # print("Highest Day of Trading Volume By Company")
    # for res in cur.fetchall():
    #     print(res[0], ": ", res[1], sep="")

    # print("\n")

    # cur.execute("""
    #     SELECT sd.name, dsi.date FROM symbols.daily_stock_info as dsi
    #         JOIN symbols.symbol_data as sd ON dsi.symbol = sd.symbol
    #         WHERE (high - low) = (
    #             SELECT MAX(high - low) FROM symbols.daily_stock_info 
    #                 WHERE dsi.symbol = symbol
    #         )
    #         GROUP BY sd.name, dsi.date
        
    # """)

    # print("Greatest Day of Difference Between High and Low By Company")
    # for res in cur.fetchall():
    #     print(res[0], ": ", res[1], sep="")

    # print("\n")

    # cur.execute("""
    #     SELECT sd.name, dsi.date FROM symbols.daily_stock_info as dsi
    #     JOIN symbols.symbol_data as sd ON dsi.symbol = sd.symbol
    #         WHERE (volume * close) = (SELECT MAX(volume * close) FROM symbols.daily_stock_info WHERE dsi.symbol = symbol)
    #         GROUP BY sd.name, dsi.date
    # """)

    # print("Day of Highest Traded Value By Company")
    # for res in cur.fetchall():
    #     print(res[0], ": ", res[1], sep="")

    # print("\n")

    # cur.execute("""
    #     SELECT sd.name FROM symbols.daily_stock_info as dsi
    #     JOIN symbols.symbol_data as sd ON dsi.symbol = sd.symbol
    #         WHERE dsi.volume = (
    #             SELECT MAX(volume) FROM symbols.daily_stock_info as dsi
    #             JOIN symbols.symbol_data as sd ON dsi.symbol = sd.symbol
    #                 WHERE sd.industry = 'Auto Manufacturers'
    #         )
    # """)


    # print("Auto Manufacturer that has the highest volume of share trades in any single day:")
    # print(cur.fetchone()[0])


# with psycopg.connect("dbname='postgres' user='postgres' host='localhost' password='postgres'") as conn:
#     with conn.cursor() as cur:
#         print("Dropping tables...")
#         cur.execute("DROP TABLE IF EXISTS symbols.daily_stock_info")
#         cur.execute("DROP TABLE IF EXISTS symbols.symbol_data CASCADE")
#         print("Done tripping tables")
