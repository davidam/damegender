#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright (C) 2022  David Arroyo Menéndez

# Author: David Arroyo Menéndez <davidam@gnu.org>
# Maintainer: David Arroyo Menéndez <davidam@gnu.org>

# This file is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation; either version 3, or (at your option)
# any later version.

# This file is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.

# You should have received a copy of the GNU General Public License
# along with Damegender; see the file LICENSE.  If not, write to
# the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor,
# Boston, MA 02110-1301 USA,

import re
import argparse
from app.dame_wikidata import DameWikidata
from app.dame_utils import DameUtils


du = DameUtils()
dw = DameWikidata()
dicc = dw.dicc_countries()

parser = argparse.ArgumentParser()
parser.add_argument('gender', default="female",
                    choices=['female', 'male'])
parser.add_argument('--total', default="us",
                    choices=dicc.keys())
parser.add_argument('--outcsv', default="names.csv")
args = parser.parse_args()

endpoint_url = 'https://query.wikidata.org/sparql'

# if du.check_connection(url,timeout=25):
male = False
female = False
if (args.gender == "female"):
    female = True
elif (args.gender == "male"):
    male = True

if female:
    gender = "    ?person wdt:P21 wd:Q6581072 . "
elif male:
    gender = "    ?person wdt:P21 wd:Q6581097 . "


query = """
SELECT ?name ?nameLabel ?count
WITH {
  SELECT ?name (count(?person) AS ?count)
  WHERE {    ?person wdt:P735 ?name .
""" + gender + """
    ?person wdt:P27 wd:""" + dicc[args.total] + """ .
  }
  GROUP BY ?name
  ORDER BY DESC(?count)
} AS %results
WHERE {
  INCLUDE %results
  SERVICE wikibase:label
          { bd:serviceParam wikibase:language "[AUTO_LANGUAGE],en". }
}
ORDER BY DESC(?count)
"""

results = dw.get_results(endpoint_url, query)

print("Dumping results to %s" % args.outcsv)

dicc_result = {}
for d in results["results"]["bindings"]:
    # names as Q010234 is a wikidata identifier not a name
    match1 = re.search(r'(Q[0-9]*)', d['nameLabel']['value'])
    # names as J. is an initial of a name and not a name
    match2 = re.search(r'(^[A-Z]\.\,*)', d['nameLabel']['value'])
    # some names as Yelena/Elena must splitted in two names
    match3 = re.search(r'(.*)\/(.*)', d['nameLabel']['value'])
    if (not (match1) and not (match2)):
        if match3:
            try:
                key = du.drop_white_space_around(match3.group(1))
                dicc_result[key] = dicc_result[key] + d['count']['value']
            except KeyError:
                dicc_result[key] = d['count']['value']

            try:
                key = du.drop_white_space_around(match3.group(2))
                dicc_result[key] = dicc_result[key] + d['count']['value']
            except KeyError:
                dicc_result[key] = d['count']['value']
        else:
            dicc_result[d['nameLabel']['value']] = d['count']['value']

    l = sorted(dicc_result.items(), reverse=False)
    dicc_result_sorted = {}
    for name, count in l:
        dicc_result_sorted[name] = count
    du.diccnames2csvfile(dicc_result_sorted, args.outcsv)
