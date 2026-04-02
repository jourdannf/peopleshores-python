from flask import Flask, render_template, jsonify, request, abort

import psycopg
import csv
import postgres_python_connect
import json

app = Flask(__name__)
app.debug = True

@app.route("/")
def hello():
    return "<H1>Hello World!</H1>"

@app.route("/reverse/<string:mystring>")
def reverse_string(mystring=None):
    return "Revers=" + mystring[::-1]

@app.route("/account/<string:account>")
def account(account=None):
    if request.args['type'] == "json":
        return jsonify(account=account)
    else:
        return "Account Page " + account

@app.route("/tplexample")
def zz():
    return render_template('mytemplate.html', myrange=range(10), myresp={'account':'099100400', 'mnemonic':'Foo'})

@app.route("/companies")
def companies():
    print(request.args.get('sym'))
    with psycopg.connect("dbname='postgres' user='postgres' host='localhost' password='postgres'") as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT * FROM symbols.symbol_data
                    WHERE (%(sym)s::text IS NULL OR symbol = %(sym)s)
            """, {"sym":request.args.get('sym')})

            return jsonify(cur.fetchall())

@app.route("/companies", methods=['POST'])
def create_company():
    company = json.loads(request.data)

    errors = None

    count = None

    with psycopg.connect("dbname='postgres' user='postgres' host='localhost' password='postgres'") as conn:
        with conn.cursor() as cur:
            try:
                cur.execute("""
                    INSERT INTO symbols.symbol_data
                    VALUES (
                        %s, %s, %s
                    )
                """, (company["symbol"], company["name"], company["industry"]))

                count = cur.rowcount

            except Exception as e:
                errors = (company["symbol"]) + " already exists in the database"
                count = -1
                print(e)

    if count == -1:
        return (errors, 404)
    elif count is None:
        abort(404)
    else:                      
        return (jsonify(company), 201)

@app.route("/companies", methods=["PATCH"])
def update_company():
    updated_info = json.loads(request.data)
    symbol = updated_info.get('symbol')
    new_company = None

    if symbol is None:
        return jsonify("Symbol is missing", 404)

    with psycopg.connect("dbname='postgres' user='postgres' host='localhost' password='postgres'") as conn:
        with conn.cursor() as cur:
            try:
                cur.execute("""
                    UPDATE symbols.symbol_data
                        SET name = (
                            CASE 
                                WHEN %(name)s::text IS NULL THEN name
                                ELSE %(name)s
                            END
                        ),
                        industry = (
                            CASE 
                                WHEN %(industry)s::text IS NULL THEN industry
                                ELSE %(industry)s
                            END
                        )
                    WHERE symbol = %(sym)s
                    RETURNING *
                """, {"sym": symbol, "name": updated_info.get('name'), "industry": updated_info.get('industry')})

                new_company = cur.fetchone()
            except Exception as e:
                print(e)
    
    return jsonify(new_company)
    

if __name__ == "__main__":
    #Different ways of running the app ...

    # Simply run the app, and go with default values, for 'localhost' on port 5000
    # app.run()

    # Run the app, only for a hostname this machine resolves to, on port 5000
    # app.run("server1", 5000)

    # Run the app, listening on all network interfaces, and get teh OS to assign a port number
    # Using named parameters
    app.run(host='0.0.0.0', port=0)

