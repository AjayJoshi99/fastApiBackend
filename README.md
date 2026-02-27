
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

### Run Additional endpoints Tests

    python -m pytest tests/test_additional_routes.py -v -W ignore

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

## Additional Endpoints

**Explain that threading helps for I/O-bound tasks.**

- I/O tasks are blocking tasks so whithout threading if we are using CPU for I/O task then it will make CPU ideal and it will block execution of other part of code. So best way to handle I/O task is to create Multiple threads and handle I/O task using threads so while one thread is blocked  other threads can continue their work.

**Why threading does NOT improve CPU-heavy computation (GIL).**

- Multithreading is process of creating multiple threads for a process. In python we have GIL which ensures isolation by allowing one thread to access resource at a time. So If we create multiple threads still at a time only one thread will execute. So we will not get actual parallelism. So if we use threading for CPU-heavy task then one thread will execute meanwhile other will wait. So in this scenario we can use multiprocessing becasue here every process will have their own memory space so no blocking which provides true parallelism.  

**Event loop**

- asyncio is built over event loop. Event loop is nothing but executes of different tasks conccurently. Suppose one task is block due to I/O task then event loop will not wait instead start execution of other ready task.

**Blocking vs non-blocking**

- Blocking events : Blocking events are those events which blocks execution of other tasks while they are under execution. Suppose we are performing 5 blocking tasks each takes 5 seconds then total execution time will be 25 seconds because if one task is under execution other can not be executed.
- Nonblocking events : Nonblocking events are those event which never blocks other tasks while they are under execution. Suppose we are performing 5 nonblocking task each takes 5 seconds then toal execution time will be 5 seconds because they are non blocking so they can execute without blocking each other.  

**GIL**

- GIL stands for Global interpretation lock. which ensures that only one thread can access resource at a time. So GIL is reason for multiple threads can not execute togather. 

**Threading vs Multiprocessing**

- Threading : Threading is process of creating multiple threads of of process. Every threads shares same heap memory. So Due to GIL only one thread at time can be executed. So thread will run conccurrently but not parallely. Threading can be used for I/O bound task which are blocking in nature. 

- Multiprocessing : Multiprocessing is process of creating multiple processes. Every process have their own memory so they can run without blocking each other.Multiprocessing are non blocking in nature so they can be used in CPU bound tasks. They provide true parallelism.

| | **Multithreading** | **Multiprocessing** |
|---|---|---|
| **Memory** | Shared | Separate |
| **Parallelism** | No | Yes |
| **Usecase** | I/O tasks | CPU tasks |
| **Nature** | Blocking | NonBlocking | 

### **Project Architecture :** 

</br>
<div style="text-align: center;">
  <img src="app/utils/images/FastAPI.drawio.png " alt="Description" style="width: 40%;">
</div>