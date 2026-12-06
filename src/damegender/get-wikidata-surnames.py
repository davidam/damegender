#!/usr/bin/python
# -*- coding: utf-8 -*-

# Copyright (C) 2022  David Arroyo Menéndez

# Author: David Arroyo Menéndez <davidam@gmail.com>
# Maintainer: David Arroyo Menéndez <davidam@gmail.com>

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

dw = DameWikidata()
dicc = dw.dicc_countries()

parser = argparse.ArgumentParser()
parser.add_argument('--total', default="us",
                    choices=dicc.keys())
parser.add_argument('--outcsv',
                    default="surnames.csv")
args = parser.parse_args()


endpoint_url = "https://query-next.wikidata.org/sparql"

query = """
PREFIX bd: <http://www.bigdata.com/rdf#>
PREFIX wd: <http://www.wikidata.org/entity/>
PREFIX wdt: <http://www.wikidata.org/prop/direct/>
PREFIX wikibase: <http://wikiba.se/ontology#>
#added before 2016-10

#defaultView:BubbleChart
SELECT ?surname ?surnameLabel ?count
WHERE
{
  {
    SELECT ?surname (COUNT(?person) AS ?count) WHERE {
      ?person (wdt:P31/wdt:P279*) wd:Q95074.
      ?person wdt:P734 ?surname.
      ?person wdt:P27 wd:""" + dicc[args.total] + """ .
    }
    GROUP BY ?surname
  }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "[AUTO_LANGUAGE],en". }
}
ORDER BY DESC(?count)
"""

results = dw.get_results(endpoint_url, query)

print("Dumping results to %s" % args.outcsv)

fo = open(args.outcsv, "w")

dicc = {}
for d in results["results"]["bindings"]:
    # surnames as Q010234 is a wikidata identifier not a name
    match1 = re.search(r'(Q[0-9]*)', d['surnameLabel']['value'])
    # url is not a surname
    match2 = re.search(r'(^http*)', d['surnameLabel']['value'])
    if not(match2) and not(match1):
        dicc[d['surnameLabel']['value']] = d['count']['value']

l = sorted(dicc.items(), reverse=False)
str0 = ""
for name, count in l:
    str0 = str0 + name + "," + count + "\n"

fo.writelines(str0)

# for result in results["results"]["bindings"]:
#     fo.write(result['surnameLabel']['value'] + "," + result['count']['value'] +  "\n");

# Cerramos el archivo
fo.close()
