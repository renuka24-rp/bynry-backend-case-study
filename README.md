# Backend Engineering Intern Case Study
Name: Renuka Patil

---

## PART 1: Code Review & Debugging

### Issues Identified
- Multiple commit() calls are used
- No validation for input data
- SKU uniqueness is not checked
- Price is not handled properly
- No error handling
- Product tied to single warehouse

### Impact
- Data inconsistency possible
- API crashes on missing data
- Duplicate SKUs create confusion
- Incorrect price calculations

### Fix Approach
While reviewing this code, I focused on identifying both technical issues and business impact.  
I improved validation, ensured SKU uniqueness, and handled transactions properly.

---

## PART 2: Database Design

### Schema
(Refer part2_schema.sql)

### Design Decisions
- Separate inventory table for multi-warehouse support
- Unique SKU constraint
- Inventory logs for tracking stock changes

### Questions
- What defines recent sales?
- Can products have multiple suppliers?
- How is threshold defined?

I tried to keep the schema simple while supporting scalability and flexibility.

---

## PART 3: API Implementation

### Assumptions
- Recent sales = last 30 days
- Default threshold = 10
- One supplier per product (simplified)

### Approach
I fetched all warehouses for the company, then iterated through inventory records.  
For each product, I checked stock level and recent sales before generating alerts.

### Edge Cases
- No supplier found
- No recent sales ignored
- Multiple warehouses handled
- Missing threshold handled

I made a few assumptions due to incomplete requirements and handled common edge cases accordingly.

---

## Future Improvements
- Optimize queries using joins
- Add pagination for large datasets
- Improve performance for large-scale systems

---

Note: This solution was implemented considering simplicity and clarity within the given time constraint.
