CREATE DATABASE phonepe;
use phonepe;
create table aggregated_insurance_state (
	id int auto_increment primary key,
	state varchar (100),
	year int,
	quarter int,
    insurance_name varchar (100),
    transaction_type varchar(100),
    transaction_count bigint,
    transaction_amount double);
alter table phonepe.aggregated_insurance_state rename column insurance_name to transaction_name;
select * from aggregated_insurance_state;
select count(*) from aggregated_insurance_state;
select distinct state from aggregated_insurance_state;
select min(year), max(year) from aggregated_insurance_state;
create table aggregated_transaction_state (
	id int auto_increment primary key,
	state varchar (100),
    year int,
    quarter int,
    transaction_category varchar (100),
    transaction_type varchar (100),
    transaction_count bigint,
    transaction_amount double);
select * from aggregated_transaction_state;
alter table phonepe.aggregated_transaction_state rename column transaction_category to transaction_name;
truncate table aggregated_insurance_state;
select * from phonepe.aggregated_insurance_state;
create table aggregated_user_state(
	id int auto_increment primary key,
    state varchar (100),
    year int,
    quarter int,
    registered_users bigint,
    app_opens bigint);
select * from phonepe.aggregated_user_state;
create table aggregated_user_device_state (
	id int auto_increment primary key,
    state varchar(100),
    year int,
    quarter int,
    brand varchar(20),
    user_count bigint,
    percentage double);
select * from phonepe.aggregated_user_device_state;
select count(*) from aggregated_transaction_state;
select count(*) from aggregated_user_state;
select count(*) from aggregated_user_device_state;
select count(distinct state) from aggregated_transaction_state;
select count(distinct state) from aggregated_user_device_state;
select count(distinct state) from aggregated_user_state;
select min(year), max(year) from aggregated_transaction_state;
select min(year), max(year) from aggregated_user_state;
select min(year), max(year) from aggregated_user_device_state;
select state, year, quarter, count(*) from aggregated_insurance_state group by state, year, quarter having count(*) > 1;
select * from aggregated_user_state where registered_users is null;
create table map_insurance_state (
	id int auto_increment primary key,
    state varchar (100),
    year int,
    quarter int,
    district varchar (100),
    latitude double,
    longitude double,
    metric double);
select * from map_insurance_state;
create table map_transaction_state(
	id int auto_increment primary key,
    state varchar(100),
    year int,
    quarter int,
    district varchar (100),
    transaction_type varchar(20),
    transaction_count bigint,
    transaction_amount double);
select * from map_transaction_state;
create table map_user_state (
	id int auto_increment primary key,
    state varchar(100),
    year int,
    quarter int,
    district varchar(100),
    registered_users bigint,
    app_opens bigint);
select * from map_user_state;
select count(*) from map_insurance_state;
select count(*) from map_transaction_state;
select count(*) from map_user_state;
select state, year, quarter, district, count(*) from map_user_state group by state, year, quarter, district having count(*) > 1;
select * from map_transaction_state where transaction_count is null or transaction_amount is null;
create table top_insurance_district_state (
	id int auto_increment primary key,
    state varchar(100),
    year int,
    quarter int,
    district varchar(100),
    insurance_type varchar(20),
    insurance_count bigint,
    insurance_amount double);
select * from top_insurance_district_state;
create table top_insurance_pincode_state(
	id int auto_increment primary key,
    state varchar(100),
    year int,
    quarter int,
    pincode varchar(20),
    insurance_type varchar(20),
    insurance_count bigint,
    insurance_amount double);
select * from top_insurance_pincode_state;
create table top_transaction_district_state (
	id int auto_increment primary key,
    state varchar(100),
    year int,
    quarter int,
    district varchar(100),
    insurance_type varchar(20),
    insurance_count bigint,
    insurance_amount double);
select * from top_transaction_district_state;
drop table top_transaction_district_state;
create table top_transaction_district_state (
	id int auto_increment primary key,
    state varchar(100),
    year int,
    quarter int,
    district varchar(100),
    transaction_type varchar(20),
    transaction_count bigint,
    transaction_amount double);
select * from top_transaction_district_state;
create table top_transaction_pincode_state(
	id int auto_increment primary key,
    state varchar(100),
    year int,
    quarter int,
    pincode varchar(20),
    transaction_type varchar(20),
    transaction_count bigint,
    transaction_amount double);
select * from top_transaction_pincode_state;
create table top_user_district_state(
	id int auto_increment primary key,
    state varchar(100),
    year int,
    quarter int,
    district varchar(100),
    registered_users bigint);
select * from top_user_district_state;
create table top_user_pincode_state (
	id int auto_increment primary key,
    state varchar(100),
    year int,
    quarter int,
    pincode varchar (20),
    registered_users bigint);
select * from top_user_pincode_state;
select count(*) from top_insurance_district_state;
select count(*) from top_insurance_pincode_state;
select count(*) from top_transaction_district_state;
select count(*) from top_transaction_pincode_state;
select count(*) from top_user_district_state;
select count(*) from top_user_pincode_state;
show tables;
select table_name, table_rows from information_schema.tables where table_schema = 'phonepe';
select state, sum(transaction_amount) as total_amount from aggregated_transaction_state group by state order by total_amount desc limit 10;
select year, sum(transaction_amount) as yearly_amount from aggregated_transaction_state group by year;
select year, quarter, sum(transaction_amount) as total_amount from aggregated_transaction_state group by year, quarter order by year, quarter;
select transaction_name, sum(transaction_amount) as total_amount from aggregated_transaction_state
	group by transaction_name order by total_amount desc;
select state, transaction_name, sum(transaction_amount) as total_amount from aggregated_transaction_state
	group by state, transaction_name;
select state, sum(transaction_amount) as total_amount from aggregated_transaction_state group by state order by total_amount asc limit 10;
select state, year, sum(transaction_amount) as yearly_amount from aggregated_transaction_state group by state, year;
select state, sum(transaction_count) as total_count, sum(transaction_amount) as total_amount from aggregated_transaction_state group by state;
select transaction_name, year, sum(transaction_amount) as yearly_amount from aggregated_transaction_state
	group by transaction_name, year order by transaction_name, year;
select district, sum(transaction_amount) as total_amount from map_transaction_state group by district order by total_amount desc limit 10;
select pincode, sum(transaction_amount) as total_amount from top_transaction_pincode_state group by pincode order by total_amount desc limit 10;
select district, sum(transaction_count) as total_count from map_transaction_state group by district order by total_count desc limit 10;
select state, sum(registered_users) as total_users from aggregated_user_state group by state order by total_users desc;
select state, sum(app_opens)/sum(registered_users) as engagement_ratio from aggregated_user_state group by state order by engagement_ratio desc;
select state, year, sum(registered_users) as total_users from aggregated_user_state group by state, year;
select state, sum(registered_users) as total_users, sum(app_opens) as total_opens from aggregated_user_state group by state;
select district, sum(registered_users) as total_users from map_user_state group by district order by total_users desc limit 10;
select state, sum(transaction_amount) as total_amount from aggregated_insurance_state group by state order by total_amount desc limit 10;
select year, quarter, sum(transaction_amount) as total_amount from aggregated_insurance_state group by year, quarter order by year, quarter;
select state, year, sum(transaction_amount) as total_amount from aggregated_insurance_state group by state, year order by state, year;
select i.state, sum(i.transaction_amount) as total_ins_amt, sum(t.transaction_amount) as total_txn_amt,
	(sum(i.transaction_amount)/sum(t.transaction_amount))*100 as insurance_penetration
    from aggregated_insurance_state i join aggregated_transaction_state t
    on i.state = t.state and i.year = t.year and i.quarter = t.quarter
    group by i.state order by insurance_penetration desc limit 10;
select district, sum(insurance_amount) as total_amount from top_insurance_district_state group by district order by total_amount desc limit 10;
select pincode, sum(insurance_amount) as total_amount from top_insurance_pincode_state group by pincode order by total_amount desc limit 10;
select state, sum(transaction_amount) as total_amount from aggregated_insurance_state group by state order by total_amount asc limit 10;