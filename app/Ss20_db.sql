CREATE DATABASE IF NOT EXISTS manager_student;
USE manager_student;

create table classrooms (
	id int primary key auto_increment,
    class_code varchar(100) not null,
    class_name varchar(100) not null
);

create table students (
	id int primary key auto_increment,
    student_code varchar(100) not null,
    full_name varchar(50) not null,
    email varchar(100) not null unique,
    class_id int,
    foreign key (class_id) references classrooms(id)
);	