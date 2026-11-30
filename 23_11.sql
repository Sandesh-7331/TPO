use tpo;
#23_11
create table Department(
dept_id int primary key,
dept_name varchar(50) unique not null,
hod varchar(50)
);
select* from Department;

create table student(
student_id int primary key,
student_name varchar(50) not null,
gender enum("Male","Female"),
city varchar(50),
dept_id int,
admission_year int,
foreign key(dept_id) references Department(dept_id)
);
select * from student;

create table Course(
course_id int primary key,
course_name varchar(50),
credits int check(credits between 2 and 6)
);
select * from Course;

create table Enrollment(
enroll_id int primary key,
student_id int,
course_id int,
marks int check(marks between 0 and 100),
foreign key(student_id) references Student(student_id),
foreign key(course_id) references Course(course_id)
);
select * from Enrollment;

insert into Department values 
(1,'Computer Engineering','Dr.Sharma'),
(2,'Information Technology','Dr.Patil'),
(3,'Electronics','Dr.Gupta'),
(4,'Mechanical','Dr.Singh'),
(5,'Civil','Dr.Nair'),
(6,'Electrical','Dr.Verma'),
(7,'AI & DS','Dr.Mehta'),
(8,'Data Science','Dr.Joshi'),
(9,'MBA','Dr.Shah'),
(10,'MCA','Dr.Kulkarni'),
(11,'Automobile','Dr.Sorte'),
(12,'EXTC','Dr.Bhoir'),
(13,'Chemical','Dr.Nerulkar'),
(14,'AIML','Dr.Kadu'),
(15,'CS','Dr.Mhatre');

INSERT INTO Student VALUES
(101,'Amit','Male','Mumbai',1,2023),
(102,'Priya','Female','Pune',2,2023),
(103,'Rahul','Male','Nashik',1,2022),
(104,'Sneha','Female','Mumbai',3,2021),
(105,'Rohan','Male','Nagpur',2,2023),
(106,'Neha','Female','Pune',4,2022),
(107,'Ajay','Male','Thane',1,2021),
(108,'Pooja','Female','Mumbai',7,2023),
(109,'Vikas','Male','Pune',7,2022),
(110,'Kiran','Female','Nashik',8,2021),
(111,'Arjun','Male','Mumbai',3,2023),
(112,'Reema','Female','Nagpur',4,2022),
(113,'Sagar','Male','Pune',5,2021),
(114,'Anjali','Female','Thane',6,2023),
(115,'Mohit','Male','Mumbai',8,2022);

INSERT INTO Course VALUES
(1,'DBMS',4),
(2,'Operating Systems',4),
(3,'Java Programming',4),
(4,'Python Programming',4),
(5,'Data Structures',5),
(6,'Computer Networks',4),
(7,'Machine Learning',5),
(8,'AI Fundamentals',5),
(9,'Software Engineering',4),
(10,'Cloud Computing',4),
(11,'Cyber Security',4),
(12,'Big Data',5),
(13,'Statistics',3),
(14,'IoT',4),
(15,'Compiler Design',4);

INSERT INTO Enrollment VALUES
(1,101,1,85),
(2,102,2,90),
(3,103,3,78),
(4,104,4,88),
(5,105,5,76),
(6,106,6,81),
(7,107,7,93),
(8,108,8,89),
(9,109,9,72),
(10,110,10,84),
(11,111,11,67),
(12,112,12,91),
(13,113,13,86),
(14,114,14,79),
(15,115,15,95);

select * from Department;
select * from Student;
select * from Course;
select * from Enrollment;

#25_11
insert into Student values
(116,'Raj','Male','Mumbai',1,2024);

update Student set city = 'Thane' where student_id = '115';

delete from Student where student_id= 116;
select * from Student;

select * from Student where student_name = 'Raj';
select * from Student where student_name like '%a';
select * from student where admission_year = 2021;
select * from Student where city = 'Mumbai';
select * from Student where student_name like 'k%';
select student_name from Student where gender = 'Female';
select * from Student where gender = 'Female' and city='Mumbai';
select * from student order by student_name;
select * from student order by student_name desc;
select * from Enrollment order by marks desc;
select max(marks) from Enrollment;
select avg(marks) from Enrollment;
select sum(marks) from Enrollment;
select dept_id, count(*) as Total_student
from student
group by dept_id;
select student_id,dept_id from Student;
select course_id, count(*) as Total_students
from Enrollment
group by course_id;

select course_id, avg(marks) as Total_students
from Enrollment
group by course_id;

select city, count(*) as Total_student
from student
group by city;

select dept_id, count(*) from student
group by dept_id
having count(*)>1;

select course_id, max(marks) from Enrollment
group by course_id
having max(marks)>80;

select course_id, avg(marks) from Enrollment
group by course_id
having avg(marks)>80;

select * from Enrollment
where marks= (select max(marks) from Enrollment);	

select * from Enrollment
where marks= (select min(marks) from Enrollment);	


select * from Student
where dept_id =( select dept_id from Student where student_name='Amit');

select * from Student
 where city= (select city from Student where student_name='Amit');

select s.student_name,d.dept_name from Student s
inner join Department d
on s.dept_id =d.dept_id;

select s.student_name, d.dept_name from Student s
left join Department d
on s.dept_id = d.dept_id;

select s.student_name, d.dept_name from Student s
right join Department d
on s.dept_id = d.dept_id;

DELIMITER //
create procedure GetOneStudent()
BEGIN
    select * from student;
END //

DELIMITER ;

call GetOneStudent();

call GetStudent();


