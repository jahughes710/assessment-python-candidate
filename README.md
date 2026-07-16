# Python Candidate assessment

## Table of Contents

- [Introduction](#introduction)
- [Basic coding questions](#basic-coding-questions)
- [Code Snippets](#code-snippets)
- [Python project start](#python-project-start)
- [Python Fundamental questions](#python-fundamental-questions)
- [Python in real world](#python-in-real-world)
- [Test approach](#test-approach)
- [Testing](#testing)
- [ETL and Data Engineering](#etl-and-data-engineering)
- [Data Test Management](#data-test-management)
- [AWS](#aws)
- [GIT](#git)
- [CI CD](#ci-cd)
- [SDLC](#sdlc)
- [Docker](#docker)
- [AI](#ai)
- [Shift left Agile](#shift-left-agile)

## Introduction

This assessment provides a variety of questions for Python engineer candidates. There are various sections for different types of questions e.g.

- `oop` folder: Object orientated Programming questions and tasks (with minimal setup)
- `api` folder: API questions and questions and tasks (with minimal setup)
- `asyncTest.py`: a basic Python asynchronous test
- `decorators.py`: a basic Python decorators test

## Basic coding questions

1. Difference between --list vs tuple vs set
2. What is list comprehension?
3. What is the difference between Deep Copy and Shallow Copy?
4. What is the difference between Generator and Iterator?
5. What is a Lambda Function?
6. Decorators: See `decorators.py`

## Code Snippets

1. What is the expected output of the below in Boolean

   ```
   a = 1
   b = 1
   a == b
   a is b
   ```

2. What is the difference between `=` and `==`. Demonstrate.

3. What is the difference between `append` and `extend`. Demonstrate.

## Python project start

1. How would you start a new python project?
2. How would you validate the libs in a python project?
3. How to install dependencies

## Python Fundamental questions

1. What is the difference between a module, a folder and a package?
2. How to add type checking?
3. How to create a cache - global
4. How to call an api
5. What is async behaviour
6. What is `__init__` and when would you use it?
7. What is a dunder method? When would you use `.__str__()` and `.__repr__()`?
8. How woud you return multiple objects in a function?
9. What is the difference between dictionary and object
10. What does `**kwargs` mean in a method?
11. What is the difference between `*args` and `**kwargs`?
12. String interpolation

## Python in real world

1. How would you resolve circular deps
2. How would you organise tests
3. Limit logs

## Test approach

1. Unit tests. What libraries would you use? How would you handle 3rd party libraries in unit tests?
2. Web e2e test
3. Test coverage
4. How would you handle retries in flaky test execution?
5. How would you optimize execution time of 5000 automation tests?

## Testing

1. What is the purpose of software testing?
2. What is the difference between verification and validation?
3. What is regression testing?
4. What is test automation?
5. What is a data quality check?
6. What is source-to-target reconciliation?
7. What information should a good defect report contain?
8. What is the purpose of testing in a CI/CD pipeline?

## ETL and Data Engineering

1. In an ELT architecture, what would you typically test?
2. How do you validate a data transformation?
3. What would you do if source and target record counts match, but data is still incorrect?
4. How would you test incremental (delta) loads?
5. What are some common data quality dimensions?
6. How would you identify duplicate records in a dataset?
7. What is data reconciliation?
8. A pipeline fails midway through processing. What would you check first?
9. How do you validate that no data was lost during migration?
10. What is the difference between data validation and data verification?
11. How do you compare data between source and target tables?
12. A business user reports incorrect totals in a dashboard. How would you investigate?discrepancy was introduced.
13. What SQL queries do you use most frequently in data testing?
14. What is a null value test?
15. How would you test a newly added column in a data pipeline?

## Data Test Management

Explain the following terms:

1. Union vs Union All
2. Different type of Joins
3. Difference in DELETE vs DROP vs TRUNCATE
4. Difference Between ROW_NUMBER() vs RANK()
5. Data masking?
6. Synthetic data?

## AWS

1. How would you test an AWS Glue ETL job?
2. What would you check if an AWS Glue job fails?
3. How would you validate data loaded into an S3-based Data Lake?
4. What are the key tests you would perform after migrating data from a Data Warehouse to AWS?checks.
5. How would you validate an AWS data pipeline end-to-end?
6. What is the role of CloudWatch in testing data pipelines?
7. How would you test incremental (delta) loads in AWS?
8. Why is IAM important for data testing?
9. A Glue job succeeds, but the target data is incorrect. What could be the reason?
10. How would you automate validation in an AWS data platform?results.

## GIT

1.Explain a situation where you would prefer rebase over merge or git merge vs git rebase
2.How would you find who introduced a bug into a file? or what is git blame
3.Difference between Git restore and git reset  or ask Revert vs Reset?
4.Difference between git pull and Fetch
5.understanding of your branching strategy
6.How to undo a commit from remote branch?

SQL queries:
Write a pseudo SQL query to demonstrate the following:

1. Find third highest salary.
2. Find duplicate records based on multiple columns.
3. Find Duplicate records

## CI CD

1. What checks would you implement in CI pipelines?

## SDLC

1. Steps
2. Quality gates

## Docker

1. What file would you need to create a docker image?
2. What is the difference between a docker image and container?
3. What command would you run to see what containers are running?
4. What command would you use to spin up and tear down a docker container?

## AI

1. Completion vs Embedding
2. Retrieval Augmented Generation (RAG) - what is it and when is it a good idea to be used?
3. e2e flow from upload to read
4. What is a Vector and a Vector database:
5. Writing a good Prompt. How do you ensure a good quality prompt?
6. Benefits of Agents and how to code
7. How to retain chat history .e.g caches.
8. How do you understand vectorisation?
9. Have db of vectors then what?
10. Hybrid Search - chunks and semantic meanings. How do you measure the accuracy of the search?
11. Retrieval -
12. How does it go from text to chunking?

## Shift left Agile
