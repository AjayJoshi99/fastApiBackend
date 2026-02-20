
 ### Project setup

    git clone https://github.com/ajay-joshi-python-ak/Backend_assignment.git
    cd Backend_assignment

    python3 -m venv venv
    source venv/bin/activate

    pip install -r requirements.txt

### Run Server

    uvicorn app.main:app --reload

Server runs at:

    http://127.0.0.1:8000
    http://127.0.0.1:8000/docs

### Run DSA tests

    python -m pytest tests/test_DSA.py -v -W ignore

### Run SQL tests

    python -m pytest tests/test_SQL.py -v -W ignore

## DSA Endpoint : 

### **Question 1 :** Write a program for computing GCD of 2 numbers with optimal data structures and less time-consuming.

**Solution :**

Algorith : 
- Here firstly I have taken two numbers as input in words.
- Then convert this words into integer.
- Then I calculate GCD without loop (using recursion).
- Then convert back integer to word.

**Time complexity :** 

O(n) 

**space complexity :**

O(n) with k = 2


### **Question 2 :** Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.

**Solution :**

Algorith : 

- Take input from user and validate as per constraints.
- User recursion for generating all combinations using pick - not pick algorithm.

**Time complexity :** 

O(2 ^ n) 

**space complexity :**

O(n) 

### **Question 3 :** Given an array of strings strs, group the anagrams together. You can return the answer in any order.

**Solution :**

Algorithm : 

- take list of string from user.
- repeat below for all string.
    - count charactors of string
    - check if we already have this type of charactors before if we have then append current string with that string.
    - if we do not have then create new entry

**space complexity :**

O(n * m * log(m)) n = no. of string, m = length of string

Space complexity : 

O(n * m)

## SQL Endpoints

Below is folder stricture for sql-endpoints: 

- app/api/v1/route contains all routes for core and analytical queries.
- app/api/v1/schema contains all pydentic models.
- app/db/model contains ORM models.
- app/services/sql_services contains services
- app/repository contains all functions with queries to databse.
- app/utils/sql_helper contains db_seed.py which enters mock data into database so our query can be evaluated.

Here we will have multiple route for update/insert as well as select so update/insert query can be vefied.
