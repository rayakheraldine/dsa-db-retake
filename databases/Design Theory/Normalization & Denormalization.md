resources: 
- https://www.youtube.com/watch?v=GFQaEYEc8_8
- Former Lecture from the course DBSM 094241 @ Technion
- https://www.datacamp.com/tutorial/normalization-in-sql

Normalized Table are easier to understand, enhance and extend and are protected from insertion, update and deletion anomalies.

the Normal Forms are sort of a set of safety levels to ensure the table is normalized. 
normal forms 1NF-5NF are the levels from minimum safety guarantee to safest.
## TL;DR 
```rich-table
---
version: 2
columns:
  - id: c_iwr7v6
    name: "**Normal Form**"
  - id: c_tcxlqp
    name: "**Requirement**"
  - id: c_jhsnlu
    name: "**What It Eliminates**"
rows:
  - id: r_zuhvhf
    cells:
      c_iwr7v6: "**1NF**"
      c_tcxlqp: Atomic values in every cell; unique rows
      c_jhsnlu: Repeating groups and multi-valued cells
  - id: r_26ni2d
    cells:
      c_iwr7v6: "**2NF**"
      c_tcxlqp: No partial dependencies on composite keys
      c_jhsnlu: Redundancy from partial key relationships
  - id: r_7bnzyo
    cells:
      c_iwr7v6: "**3NF**"
      c_tcxlqp: No transitive dependencies
      c_jhsnlu: Indirect dependencies between non-key columns
  - id: r_yzez2r
    cells:
      c_iwr7v6: "**BCNF**"
      c_tcxlqp: Every determinant is a candidate key
      c_jhsnlu: Anomalies missed by 3NF
  - id: r_3yi126
    cells:
      c_iwr7v6: "**4NF**"
      c_tcxlqp: No multi-valued dependencies
      c_jhsnlu: Independent multi-valued attributes
  - id: r_w8vs3h
    cells:
      c_iwr7v6: "**5NF**"
      c_tcxlqp: No join dependencies
      c_jhsnlu: Redundancy from lossy table decompositions
theme: grid
locked: true
---
```
## Functional Dependencies
an FD defines a relationship between sets of attributes with in a relational db.
It determines the value of one attribute based on another related column.
i.e. The functional dependency <span style="color:rgb(0, 112, 192)"><b>D → H</b></span> holds in a relation if every two rows that have the same <span style="color:rgb(0, 112, 192)"><b>D</b></span> value, also have the same <span style="color:rgb(0, 112, 192)"><b>H</b></span> value.
### Formal definition:
- Let R be a schema of a relation, that contains the sets of attributes X and Y
- Let r be an instance of R 
- Then,<span style="color:rgb(192, 0, 0)"> <span style="color:rgb(0, 112, 192)">X→ Y</span></span> holds in r if for every two tuples s and t in r, 
	- – if s[X]=t[X] then s[Y]=t[Y] 
- Question: When does X→ Y not hold in r?
	There are at least two tuples in r, say s and t,
	such that: s[X]=t[X], but s[Y] != t[Y]

## Normal Forms

### 1NF
it ensures that every column cell contains only atomic values, meaning a single cell can't hold multiple values.
### 2NF
it builds on 1NF by ensuring there are no partial dependencies on the primary key. In simpler terms, all non-key attributes must depend on the entire primary key and not just part of it.
### 3NF
3NF builds on 2NF by eliminating transitive dependencies. A transitive dependency occurs when a non-key attribute depends on another non-key attribute, which in turn depends on the primary key. It basically takes its meaning from the transitive law.
* composite PK is a combination of 2+ columns that together uniquely identify a row.
### BCNF
a stricter version of 3NF that ensures that every determinant (a set of attributes that uniquely identify a row) in a table is a candidate key (a minimal set of attributes that uniquely identify a row). 
The whole essence of this is that all determinants should be able to serve as primary keys.
In other words, if **X —> Y** holds, X must be a candidate key (superkey) of the relation.

### 4NF
4NF typically applies to situations where a single attribute might have multiple dependent attributes that don’t directly relate to the primary key.
A relation R is in 4NF if and only if the following conditions are satisfied: 
1. It should be in the BCNF.
2. The table should not have any Multi-valued Dependency.

### 5NF
ensures that no additional information can be derived by joining the tables together that wasn’t already available in the separate tables.
Meaning its in 4NF and It cannot be broken down into smaller tables without losing data.