# The King Arthur and Queen Margaret Family Tree App

A Simple Python app that lets you add a new child in the family tree and give you
a list of people corresponding to relationship.

I would be deeply thankful if you have any comments for your observations and 
issues encountered while using the app for more improvements in the future.

##Solution for the Problem
I am just using a JSON file as a storage where I can map the family tree. with
JSON file I can create a simple code that can simply add a child info on it.

the tricky part is finding the list of people corresponding to the name and relationship
given like siblings, in-laws and aunt or uncle. 

Since there is no built-in function in python that can access keys back from the
target person that is pointed at, I used a recursive depth-first search over a nested 
dictionary structure to solve the problem.

I also use Abstract Factory design pattern on the structure of getting relationships.

## Storage
tree.json 

You can view it by opening the file or view it on the structure panel of your IDE.

## Installation
Assuming you already Cloned the repo of this project and have it already on your 
local Machine.

- Create a virtual environment
command : python3 -m venv venv

- Activate virtual environment
command : source venv/bin/activate

- Install Dependencies 
command : pip install -r requirements.txt


## Usage
Edit input_value.txt

Adding a Child
=======================
Structure For Adding a Child
ADD_CHILD "Mothers-Name" "Child-Name" "Child-Gender"

Example value inside input_value.txt:
ADD_CHILD Flora Stella Female

*Note : 
    - make sure that the Mother's Name existed on the tree.json
    - avoid using double names on child name like "Harley Queen". it will cause an error
    - Gender is also strictly limited to Male and Female only. using other gender
      will get Pydantic validation error.

Expected Outputs :
PERSON_NOT_FOUND - if the Mothers-Name doesn't exist on the family tree
CHILD_ADDED - if the child successfully added on the tree
CHILD_ADDITION_FAILED - if the Mothers-Name existed on the tree but not yet allowed
                        to have a child.

Get Relationship
=========================
Structure for getting relationship
GET_RELATIONSHIP "Name" "Relationship"

Example value inside input_value.txt:
GET_RELATIONSHIP Flora Siblings

Available relationships to find:
Siblings
Son
Daughter
Brother-In-law
Sister-In-law
Maternal-Aunt
Paternal-Aunt
Maternal-Uncle
Paternal-Uncle

Expected Outputs :
PERSON_NOT_FOUND - if the name doesn't exist on the family tree
None - if the name exist on the family tree but no relatives found
List of People - if there is a relative found on the tree

## To Run the App on The Terminal
python main.py
