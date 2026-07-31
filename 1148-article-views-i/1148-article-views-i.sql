# Write your MySQL query statement below
select DISTINCT author_id as id
from Views 
where author_id = viewer_id
order by id ASC;

# DISTINCT => Removes Duplicate
# As => return a particular atribute as desired name
# Order by => used to sort the records