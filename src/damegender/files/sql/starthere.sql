--
-- Copyright (C) 2026  David Arroyo Menéndez (davidam@gmail.com)
-- This file is part of Damegender.

-- Author: David Arroyo Menéndez <davidam@gmail.com>
-- Maintainer: David Arroyo Menéndez <davidam@gmail.com>

-- This file is free software; you can redistribute it and/or modify
-- it under the terms of the GNU General Public License as published by
-- the Free Software Foundation; either version 3, or (at your option)
-- any later version.

-- This file is distributed in the hope that it will be useful,
-- but WITHOUT ANY WARRANTY; without even the implied warranty of
-- MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
-- GNU General Public License for more details.

-- You should have received a copy of the GNU General Public License
-- along with DameGender; see the file GPL.txt.  If not, write to
-- the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor,
-- Boston, MA 02110-1301 USA,

CREATE DATABASE damegender CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
use damegender;

CREATE TABLE Names (
    NameId int NOT NULL AUTO_INCREMENT,
    NameEn varchar(255) NOT NULL,
    Frequency int NOT NULL,
    PercentageMales float NOT NULL,
    PercentageFemales float NOT NULL,
    PRIMARY KEY (NameId)
);

insert into Names (NameEn, Frequency, PercentageMales, PercentageFemales) values ('LAURA',1657071,0.1592569057089286,99.84074309429107);


-- CREATE TABLE Countries (
--     CountryId int NOT NULL AUTO_INCREMENT,
--     Locale varchar(255) NOT NULL,
--     Name_en varchar(255),
--     PRIMARY KEY (CountryId)
-- );

-- insert into Countries values (1, 'au', 'Australia');
-- insert into Countries values (2, 'be', 'Belgium');
-- insert into Countries values (3, 'ca', 'Canada');
-- insert into Countries values (4, 'es', 'Spain');
-- insert into Countries values (5, 'fi', 'Finland');
-- insert into Countries values (6, 'ie', 'Ireland');
-- insert into Countries values (7, 'is', 'Island');
-- insert into Countries values (8, 'it', 'Italy');
-- insert into Countries values (9, 'nz', 'Norway');
-- insert into Countries values (10, 'pt', 'Portugal');
-- insert into Countries values (11, 'uk', 'United Kingdom');
-- insert into Countries values (12, 'us', 'United States of America');
-- insert into Countries values (13, 'uy', 'Uruguay');

-- CREATE TABLE Names (
--     NameId int NOT NULL AUTO_INCREMENT,
--     Name varchar(255) NOT NULL,
--     CountryId int NOT NULL,
--     Frequency int NOT NULL,
--     PRIMARY KEY (NameId),
--     INDEX country (CountryId),
--     FOREIGN KEY (CountryId)
--     	    REFERENCES Countries(CountryId)
-- 	    ON DELETE CASCADE ON UPDATE CASCADE
-- );
