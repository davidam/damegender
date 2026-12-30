#!/usr/bin/python3
# -*- coding: utf-8 -*-
#  Copyright (C) 2026 David Arroyo Menéndez

#  Author: David Arroyo Menéndez <davidam@gmail.com>
#  Maintainer: David Arroyo Menéndez <davidam@gmail.com>
#  This file is free software; you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation; either version 3, or (at your option)
#  any later version.
#
#  This file is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#
#  You should have received a copy of the GNU General Public License
#  along with Damegender; see the file LICENSE.  If not, write to
#  the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor,
#  Boston, MA 02110-1301 USA,


# Python program to read CSV file line by line
# import necessary packages
import csv

file = open("interall.sql", "w")

# Open file
with open('../names/names_inter/interall.csv') as file_obj:

    # Create reader object by passing the file
    # object to reader method
    reader_obj = csv.reader(file_obj)

    # Iterate over each row in the csv
    # file using reader object
    for row in reader_obj:
        file.write("insert into Names (NameEn, Frequency, PercentageMales, PercentageFemales) values (\"" + row[0] + "\"," + row[1] + "," + row[2] +","+ row[3] +");\n")
        print("insert into Names (NameEn, Frequency, PercentageMales, PercentageFemales) values ('" + row[0] + "'," + row[1] + "," + row[2] +","+ row[3] +");")
file.close()
