#!/usr/bin/python3
# -*- coding: utf-8 -*-

# Copyright (C) 2020  David Arroyo Menéndez (davidam@gmail.com)
# This file is part of Damegender.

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
# along with DameGender; see the file GPL.txt.  If not, write to
# the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor,
# Boston, MA 02110-1301 USA,


from unittest import TestCase
from app.dame_wikidata import DameWikidata

import collections
collections.Callable = collections.abc.Callable

dw = DameWikidata()

class TestDameWikidata(TestCase):
    def test_get_results(self):
        endpoint_url = "https://query-next.wikidata.org/sparql"

        query = """
#Gatos
#title: Cats
SELECT ?item ?itemLabel
WHERE
{
  ?item wdt:P31 wd:Q146. # Debe ser un gato

  SERVICE wikibase:label {
    bd:serviceParam wikibase:language "[AUTO_LANGUAGE],mul,en".
  } # Ayuda a obtener la etiqueta en tu idioma; si no es así, entonces default for all languages, y si tampoco, en inglés.
}"""
        r = dw.get_results(endpoint_url, query)
        self.assertTrue(len(r["results"]["bindings"]) > 10)

    def test_get_results2(self):
        endpoint_url = "https://query-next.wikidata.org/sparql"

        query = """#Número de personas en Wikidata
#title: Número de personas en Wikidata
SELECT (COUNT(*) AS ?count)
WHERE {
  ?item wdt:P31 wd:Q5 .
}"""
        r = dw.get_results(endpoint_url, query)
        num_people = int(r["results"]["bindings"][0]["count"]["value"])
        self.assertTrue(num_people > 10000)
