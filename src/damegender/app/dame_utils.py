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

import unidecode
import unicodedata
import re
import os
import csv
import json
import requests


class DameUtils():

    def dicc_dataset(self, sex):
        # given the gender (sex) returns a dictionary where the key is
        # the country and the value is the path with names and sex
        if ((sex == "male") or (sex == "males") or (sex == 1)):
            path = {# COUNTRIES
                    "ad": "files/names/names_ad/admales.csv",
                    "ae": "files/names/names_ae/aemales.csv",
                    "ar": "files/names/names_ar/armales.csv",
                    "at": "files/names/names_at/atmales.csv",
                    "au": "files/names/names_au/aumales.csv",
                    "be": "files/names/names_be/bemales.csv",
                    "br": "files/names/names_br/brmales.csv",
                    "ca": "files/names/names_ca/camales.csv",
                    "ch": "files/names/names_ch/chmales.csv",
                    "cl": "files/names/names_cl/clmales.csv",
                    "cn": "files/names/names_cn/cnmales.csv",
                    "de": "files/names/names_de/demales.csv",
                    "dk": "files/names/names_dk/dkmales.csv",
                    "es": "files/names/names_es/esmales.csv",
                    "fi": "files/names/names_fi/fimales.csv",
                    "fr": "files/names/names_fr/frmales.csv",
                    "gb": "files/names/names_gb/gbmales.csv",
                    "ie": "files/names/names_ie/iemales.csv",
                    "ine": "files/names/names_es/esmales.csv",
                    "inter": "files/names/names_inter/intermales.csv",
                    "is": "files/names/names_is/ismales.csv",
                    "it": "files/names/names_it/itmales.csv",
                    "mx": "files/names/names_mx/mxmales.csv",
                    "no": "files/names/names_no/nomales.csv",
                    "nz": "files/names/names_nz/nzmales.csv",
                    "pt": "files/names/names_pt/ptmales.csv",
                    "ru": "files/names/names_ru/rumales.csv",
                    "ru_ru": "files/names/names_ru/rumales.csv",
                    "ru_en": "files/names/names_ru/rumales.en.csv",
                    "se": "files/names/names_se/semales.csv",
                    "si": "files/names/names_si/simales.csv",
                    # "tr": "files/names/names_tr/trmales.csv",
                    "us": "files/names/names_us/usmales.csv",
                    "usa": "files/names/names_us/usmales.csv",
                    "uy": "files/names/names_uy/uymales.csv",
                    # LANGUAGES
                    "arabic": "files/names/languages/arabicmales.csv",
                    "english": "files/names/languages/englishmales.csv",
                    "finnish": "files/names/languages/finnishmales.csv",
                    "french": "files/names/languages/frenchmales.csv",
                    "german": "files/names/languages/germanmales.csv",
                    "portuguese": "files/names/languages/portuguesemales.csv",
                    "spanish": "files/names/languages/spanishmales.csv"}
        elif ((sex == "female") or (sex == "females") or (sex == 0)):
            path = {
                    "ad": "files/names/names_ad/adfemales.csv",
                    "ae": "files/names/names_ae/aefemales.csv",
                    "ar": "files/names/names_ar/arfemales.csv",
                    "at": "files/names/names_at/atfemales.csv",
                    "au": "files/names/names_au/aufemales.csv",
                    "be": "files/names/names_be/befemales.csv",
                    "br": "files/names/names_br/brfemales.csv",
                    "ca": "files/names/names_ca/cafemales.csv",
                    "ch": "files/names/names_ch/chfemales.csv",
                    "cl": "files/names/names_cl/clfemales.csv",
                    "cn": "files/names/names_cn/cnfemales.csv",
                    "de": "files/names/names_de/defemales.csv",
                    "dk": "files/names/names_dk/dkfemales.csv",
                    "es": "files/names/names_es/esfemales.csv",
                    "fi": "files/names/names_fi/fifemales.csv",
                    "fr": "files/names/names_fr/frfemales.csv",
                    "gb": "files/names/names_gb/gbfemales.csv",
                    "ie": "files/names/names_ie/iefemales.csv",
                    "ine": "files/names/names_es/esfemeninos.csv",
                    "inter": "files/names/names_inter/interfemales.csv",
                    "is": "files/names/names_is/isfemales.csv",
                    "it": "files/names/names_it/itfemales.csv",
                    "mx": "files/names/names_mx/mxfemales.csv",
                    "no": "files/names/names_no/nofemales.csv",
                    "nz": "files/names/names_nz/nzfemales.csv",
                    "pt": "files/names/names_pt/ptfemales.csv",
                    "ru": "files/names/names_ru/rufemales.csv",
                    "ru_ru": "files/names/names_ru/rufemales.csv",
                    "ru_en": "files/names/names_ru/rufemales.en.csv",
                    "se": "files/names/names_se/sefemales.csv",
                    "si": "files/names/names_si/sifemales.csv",
                    # "tr": "files/names/names_tr/trfemales.csv",
                    "us": "files/names/names_us/usfemales.csv",
                    "usa": "files/names/names_us/usfemales.csv",
                    "uy": "files/names/names_uy/uyfemales.csv",
                    # LANGUAGES
                    "arabic": "files/names/languages/arabicfemales.csv",
                    "english": "files/names/languages/englishfemales.csv",
                    "finnish": "files/names/languages/finnishfemales.csv",
                    "french": "files/names/languages/frenchfemales.csv",
                    "german": "files/names/languages/germanfemales.csv",
                    "portuguese": "files/names/languages/portuguesefemales.csv",
                    "spanish": "files/names/languages/spanishfemales.csv"}

        elif ((sex == "all") or (sex == 2)):
            path = {"ar": "files/names/names_ar/arall.csv",
                    "at": "files/names/names_at/atall.csv",
                    "au": "files/names/names_au/auall.csv",
                    "be": "files/names/names_be/beall.csv",
                    "br": "files/names/names_br/brall.csv",
                    "ca": "files/names/names_ca/caall.csv",
                    "cl": "files/names/names_cl/clall.csv",
                    "cn": "files/names/names_cn/cnall.csv",
                    "de": "files/names/names_de/deall.csv",
                    "dk": "files/names/names_dk/dkall.csv",
                    "es": "files/names/names_es/esall.csv",
                    "fi": "files/names/names_fi/fiall.csv",
                    "fr": "files/names/names_fr/frall.csv",
                    "gb": "files/names/names_gb/gball.csv",
                    "ie": "files/names/names_ie/ieall.csv",
                    "ine": "files/names/names_es/esall.csv",
                    "inter": "files/names/names_inter/interall.csv",
                    "is": "files/names/names_is/isall.csv",
                    "it": "files/names/names_it/itall.csv",
                    "mx": "files/names/names_mx/mxall.csv",
                    "no": "files/names/names_no/noall.csv",
                    "nz": "files/names/names_nz/nzall.csv",
                    "pt": "files/names/names_pt/ptall.csv",
                    "ru": "files/names/names_ru/ruall.csv",
                    "ru_ru": "files/names/names_ru/ruall.csv",
                    "ru_en": "files/names/names_ru/ruall.en.csv",
                    "se": "files/names/names_si/seall.csv",
                    "si": "files/names/names_si/siall.csv",
                    # "tr": "files/names/names_tr/trall.csv",
                    "us": "files/names/names_us/usall.csv",
                    "usa": "files/names/names_us/usall.csv",
                    "uy": "files/names/names_uy/uyall.csv",
                    # LANGUAGES
                    "arabic": "files/names/languages/arabicall.csv",
                    "english": "files/names/languages/englishall.csv",
                    "finnish": "files/names/languages/finnishall.csv",
                    "french": "files/names/languages/frenchall.csv",
                    "german": "files/names/languages/germanall.csv",
                    "portuguese": "files/names/languages/portugueseall.csv",
                    "spanish": "files/names/languages/spanishall.csv"}

        return path

    def string2array(self, string):
        # given a string returns an array splitted by white spaces
        res = ""
        string = unidecode.unidecode(string)
        if re.search(r' ', string):
            res = re.sub(r' +', ' ', string)
        array = res.split(' ')
        return array

    def is_not_blank(self, s):
        # given a string returns True if it is not white spaces
        return bool(s and s.strip())

    def various_words_p(self, s):
        # given a string returns True if the are several words
        match = re.search(r"( ?(\w+)( \w)+)|( ?(\w+)(\+\w)+)", s)
        if match:
            return 1
        else:
            return 0

    def represents_int(self, s):
        # returns true if the string s is an integer
        try:
            int(s)
            return True
        except ValueError:
            return False

    def split(self, arr, size):
        # TODO: to replace split name by divide_in_fragments
        arrs = []
        while len(arr) > size:
            pice = arr[:size]
            arrs.append(pice)
            arr = arr[size:]
        arrs.append(arr)
        return arrs

    def path2file(self, s):
        # given s replaces white spaces or slash symbols in
        # the string by underscore
        aux = ""
        for c in unicodedata.normalize('NFD', str(s)):
            if ((c == ' ') | (c == '/')):
                aux = aux + "_"
            else:
                aux = aux + c
        return aux

    def drop_dots(self, s):
        # given s removes dots symbols in the string
        aux = ""
        for c in unicodedata.normalize('NFD', str(s)):
            if (c != '.'):
                aux = aux + c
        return aux

    def drop_quotes(self, s):
        # given s removes quotes symbols in the string
        aux = ""
        for c in unicodedata.normalize('NFD', str(s)):
            if ((c != '"') and (c != "'")):
                aux = aux + c
        return aux

    def drop_external_quotes(self, s):
        # given s removes quotes symbols
        # in element zero and in the last element
        aux = ""
        c = unicodedata.normalize('NFD', str(s))
        i = 0
        n = len(c)-1
        while (i <= n):
            if (i == 0):
                if ((c[0] != '"') and (c[0] != "'")):
                    aux = aux + c[i]
            elif (i == n):
                if ((c[n] != '"') and (c[n] != "'")):
                    aux = aux + c[i]
            else:
                aux = aux + c[i]
            i = i + 1
        return aux

    # def drop_internal_symbols(self, s, li):
    #     # given s removes not alfanumeric symbols
    #     aux = ""
    #     c = unicodedata.normalize('NFD', str(s))
    #     i = 0
    #     n = len(s)
    #     while (i < n):
    #         if not(s[i] in li):
    #             aux = aux + c[i]
    #         i = i + 1
    #     return aux

    def drop_external_symbols(self, s, li):
        # given s removes symbols contained in li
        # in element zero and in the last element
        aux = ""
        c = unicodedata.normalize('NFD', str(s))
        i = 0
        n = len(c)-1
        while (i <= n):
            if (i == 0):
                if not (c[i] in li):
                    aux = aux + c[i]
            elif (i == n):
                if not (c[i] in li):
                    aux = aux + c[i]
            else:
                aux = aux + c[i]
            i = i + 1
        return aux

    def drop_all_external_symbols(self, s, li):
        # given s removes all symbols contained in li
        # in external positions of a string (name)
        m = re.match(r"(.*)([a-z]|[A-Z])+(.*)", s)
        if ((li != []) and (s != []) and m):
            while ((s[0] in li) or (s[-1] in li)):
                s = self.drop_external_symbols(s, li)
        return s

    def drop_white_space(self, s):
        # given s removes white space symbols
        aux = ""
        for c in unicodedata.normalize('NFD', str(s)):
            if (c != ' '):
                aux = aux + c
        return aux

    def drop_numbers_in_string(self, s):
        # given s removes white space symbols
        aux = ""
        for c in unicodedata.normalize('NFD', str(s)):
            match = re.search(r'[0-9]', c)
            if not(match):
                aux = aux + c
        return aux

    def force_whitespaces(self, s):
        # replace underscore, hyphens, ... by white spaces
        aux = ""
        for c in unicodedata.normalize('NFD', str(s)):
            if ((c == "_") or (c == '-')):
                aux = aux + " "
            else:
                aux = aux + c
        return aux

    def single_hyphen_p(self, s):
        # given s returns true if exists only one -
        cnt = 0
        for c in unicodedata.normalize('NFD', str(s)):
            if (c == '-'):
                cnt = cnt + 1
        if (cnt == 1):
            boolean = True
        else:
            boolean = False
        return boolean

    def replace_single_hyphen(self, s):
        # given the string s replace hyphen by a white space
        if (self.single_hyphen_p(s)):
            aux = ""
            for c in unicodedata.normalize('NFD', str(s)):
                if (c != '-'):
                    aux = aux + c
                else:
                    aux = aux + " "
        return aux

    def white_space_inside_by(self, s, by):
        # given the string s and the character by replaces white
        # spaces by the s character
        inside = 0
        aux = ""
        string = self.drop_white_space_around(s)
        for c in unicodedata.normalize('NFD', str(string)):
            if (c == ' '):
                aux = aux + by
            else:
                aux = aux + c
        return aux

    def drop_white_space_around(self, s):
        # deleting white spaces around a string
        aux = ""
        arr = unicodedata.normalize('NFD', str(s))
        i = 0
        j = len(arr)
        while (i != j):
            if (arr[i] == " "):
                aux = ""
            else:
                aux = aux + arr[i]
                j = i + 1
            i = i + 1
        j = -1
        while (len(arr) > i) and (i != j):
            if (arr[i] != " "):
                aux = aux + arr[i]
            elif ((arr[i] == " ") and (len(arr) == (i+1))):
                j = i+1
            elif ((arr[i] == " ") and (arr[i+1].isalpha())):
                aux = aux + arr[i]
            else:
                j = i+1
            i = i+1
        return aux

    def drop_accents(self, s):
        # given a string s delete accents
        return ''.join((c for c in unicodedata.normalize('NFD', s)
                        if unicodedata.category(c) != 'Mn'))

    def drop_pwd(self, s):
        # given a path drop the part of the that is pwd command
        cwd = os.getcwd()
        result = ""
        if re.search(cwd, s):
            result = re.sub(cwd+'/', '', s)
        return result

    def string_contains_email(self, s):
        # given the string s returns true if it seems an email
        r1 = r"(.*)([\w\.\+\-]+\@[\w\.\+\-]+\.[a-z]{2,3})(.*)"
        r0 = re.match(r1, s)
        if r0:
            bool0 = True
        else:
            bool0 = False
        return bool0

    def string_decoded(self, s):
        # given the string s returns the string without accents
        newstring = ""
        latin = re.compile('[a-zA-Z]+')
        for char in unicodedata.normalize('NFC', s):
            newstring = newstring + unidecode.unidecode(char)
        return newstring

    def string_contains_only_chars_and_white_spaces(self, s):
        # given the string s returns true if it contains only chars
        newstring = self.string_decoded(s)
        r1 = r"^([A-Z]*|[a-z]*| )*$"
        r0 = re.match(r1, newstring)
        if r0:
            bool0 = True
        else:
            bool0 = False
        return bool0

    def email_string2username(self, s):
        # given the string s returns the gender
        if self.string_contains_email(s):
            r1 = re.match(r"([\w\.\+\-]+)\@([\w]+\.[a-z]{2,3})",
                          "davidam@gnu.org")
            username = r1.group(1)
            hostname = r1.group(2)
        else:
            username = s
        return username

    def identity2name_email(self, s):
        # given a string identify name and email in the string
        string1 = self.drop_accents(s)
        string2 = self.drop_quotes(string1)
        r1 = r"([\w+ ]*)<([\w\.\+\-]+\@[\w\.\+\-]+\.[a-z]{2,3})>"
        r0 = re.match(r1, string2)
        if r0:
            fullname = r0.group(1)
            email = r0.group(2)
        else:
            fullname = s
            email = ""
        fullname = self.drop_white_space_around(fullname)
        return [fullname, email]

    def same_identity(self, string1, string2):
        # given two strings with fullnames returns True
        # when is the same person or identity
        same_identity = False
        string1 = self.drop_accents(string1)
        string2 = self.drop_accents(string2)
        identity1 = self.identity2name_email(string1)
        fullname1 = identity1[0]
        email1 = identity1[1]
        identity2 = self.identity2name_email(string2)
        fullname2 = identity2[0]
        email2 = identity2[1]
        if (string1 == string2):
            same_identity = True
        elif (fullname1 == fullname2):
            same_identity = True
        elif ((email1 == email2) and
              ((fullname1 in fullname2) or (fullname2 in fullname1))):
            same_identity = True
        else:
            same_identity = False
        return same_identity

    def list2lower(self, l1):
        # returns a list with lower elements
        l2 = [element.lower() for element in l1]
        return l2

    def num_columns_in_csv(self, csvpath, *args, **kwargs):
        delimiter = kwargs.get('delimiter', ',')
        # returns the number of columns in a csv file
        with open(csvpath, 'r') as csvfile:
            first_line = csvfile.readline()
            ncol = first_line.count(delimiter) + 1
            sreader = csv.reader(csvfile, delimiter=',', quotechar='|')
            eqcol = True
            for row in sreader:
                newcol = len(row)
                if (newcol == ncol):
                    eqcol = (eqcol and True)
                else:
                    eqcol = False
        if not(eqcol):
            ncol = -1
        return ncol

    def csvcolumn2list(self, csvpath,  *args, **kwargs):
        # make a list from a column in a csv file
        position = kwargs.get('position', 0)
        header = kwargs.get('header', True)
        delimiter = kwargs.get('delimiter', ',')
        quotechar = kwargs.get('quotechar', '|')
        l1 = []
        with open(csvpath) as csvfile:
            rowreader = csv.reader(csvfile,
                                   delimiter=delimiter,
                                   quotechar=quotechar)
            if header:
                next(rowreader, None)
            for row in rowreader:
                l1.append(row[position])
        return l1

    def eq_columns_in_csv(self, csvpath, *args, **kwargs):
        delimiter = kwargs.get('delimiter', ',')
        quotechar = kwargs.get('quotechar', '|')
        # returns the number of columns in a csv file
        with open(csvpath, 'r') as csvfile:
            first_line = csvfile.readline()
            rowreader = csv.reader(csvfile,
                                   delimiter=delimiter,
                                   quotechar=quotechar)
            ncol = first_line.count(delimiter) + 1
        boolean = True
        with open(csvpath) as csvfile:
            rowreader = csv.reader(csvfile,
                                   delimiter=delimiter,
                                   quotechar=quotechar)
            for row in rowreader:
                ncoli = first_line.count(delimiter) + 1
                if (boolean and (ncol == ncoli)):
                    boolean = True
        return boolean

    def find_max_and_min_in_column(self, path, column_position,
                                   *args, **kwargs):
        # path must contain a column of integers and
        # the maximum and minimum must be returned.
        header = kwargs.get('header', True)
        delimiter = kwargs.get('delimiter', ',')
        l1 = []
        l1 = self.csvcolumn2list(path, position=column_position,
                                 header=header, delimiter=delimiter)
        maxi = int(l1[0])
        mini = int(l1[0])
        for elem in l1:
            elemint = int(elem)
            if (elemint > maxi):
                maxi = elemint
            if (elemint < mini):
                mini = elemint
        dicc = {}
        dicc["min"] = mini
        dicc["max"] = maxi
        return dicc

    def csv2list(self, csvpath, *args, **kwargs):
        # make a list from a csv file
        header = kwargs.get('header', True)
        delimiter = kwargs.get('delimiter', ',')
        noemptyfield = kwargs.get('noemptyfield', False)
        deletewhitespaces = kwargs.get('deletewhitespaces', False)
        deletequotes = kwargs.get('deletequotes', False)
        quotechar = kwargs.get('quotechar', None)
        l1 = []
        with open(csvpath) as csvfile:
            sexreader = csv.reader(csvfile,
                                   delimiter=delimiter,
                                   quotechar=quotechar)
            if header:
                next(sexreader, None)
            for row in sexreader:
                if (row != []):
                    if ((noemptyfield is False) or (row[noemptyfield] != "")):
                        i = 0
                        while (i < len(row)):
                            if deletewhitespaces:
                                row[i] = drop_white_spaces(row[i])
                            if deletequotes:
                                row[i] = drop_quotes(row[i])
                            i = i + 1
                        l1.append(row)
        return l1

    def reduce_csv_columns_to_name_and_freq(self, csvpath, *args, **kwargs):
        # pass a csv to another csv with name and frequency
        name = kwargs.get('name', 0)
        freq = kwargs.get('freq', 1)
        respath = kwargs.get('respath', 'files/tmp/respath.csv')
        l1 = self.csv2list(csvpath, header=False)
        fo = open(respath, "w")
        for i in l1:
            strname = self.drop_quotes(str(i[name]))
            strname = self.drop_white_space_around(strname)
            strfreq = self.drop_white_space_around(str(i[freq]))
            fo.write(strname + "," + strfreq + "\n")
        fo.close()
        return 1

    def csv_columns_to_dict_with_name_and_freq(self, csvpath, *args, **kwargs):
        # to convert csv columns to dictionary with name and frequency
        name = kwargs.get('name', 0)
        freq = kwargs.get('freq', 1)
        respath = kwargs.get('respath', 'files/tmp/respath.csv')
        l1 = self.csv2list(csvpath, header=False)
        dicc = {}
        for i in l1:
            strname = self.drop_quotes(str(i[name]))
            strname = self.drop_white_space_around(strname)
            strfreq = self.drop_white_space_around(str(i[freq]))
            dicc[strname] = int(strfreq)
        return dicc

    def lists2csvfile(self, listoflists, csvpath, *args, **kwargs):
        # given a list make a csv file
        samelen = True
        length0 = listoflists[0]
        name_position = kwargs.get('name_position', 0)
        frequency_position = kwargs.get('frequency_position', 1)
        for l1 in listoflists:
            if (length0 == len(l1)):
                samelen = samelen and True
            else:
                samelen = samelen and False
        fo = open(csvpath, "w")
        for l2 in listoflists:
            fo.write(l2[name_position], l2[frequency_position])
        fo.close()
        return 1

    def dicc2csvfile(self, dicc, csvpath):
        # given a simple dictionary make a csv file
        with open(csvpath, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(dicc.keys())  # Write header
            writer.writerow(dicc.values())  # Write values
        return 1


    def diccnames2csvfile(self, dicc, csvpath):
        # given a dictionary where the names are keys make a csv file
        # where the first column are names and the second column is
        # the value of the name in the dictionary
        fo = open(csvpath, "w")
        for l1 in dicc.keys():
            fo.write(str(l1) + "," + str(dicc[l1]) + "\n")
        fo.close()
        return 1

    def detect_duplicated(self, l1):
        # given a list l1 returns a boolean as true
        # if there are some element duplicated
        if (len(l1) == 0):
            return []
        else:
            nodup = []
            for i in l1:
                if (not (i in nodup)):
                    nodup.append(i)
        duplicated_bool = (l1 != nodup)
        return duplicated_bool

    def delete_duplicated(self, l1):
        # given a list l1 returns a new list without duplicated elements
        if (len(l1) == 0):
            return []
        else:
            nodup = []
            for i in l1:
                if (not (i in nodup)):
                    nodup.append(i)
        return nodup

    def delete_duplicated_identities(self, l1):
        # given a list delete duplicated identities
        s = []
        for i in l1:
            if not (i in s):
                identity_dup = False
                for j in s:
                    identity_dup = (identity_dup or self.same_identity(i, j))
                if (not (identity_dup)):
                    s.append(i)
        return s

    def clean_list(self, l1):
        # given a list drop elements with a pattern
        if (len(l1) == 0):
            print([])
        else:
            aux = []
            for i in l1:
                if ((i != "") and (not (re.search(r' ?.*@.*\..*', i)))):
                    aux = aux + [i]
        return aux

    def files_one_level(self, directory):
        # given a folder returns a list with the files
        f = os.popen('find ' + directory)
        l1 = []
        for line in f:
            fields = line.strip().split()
            l1.append(fields[0])
        return l1

    def files_one_level_drop_pwd(self, directory):
        # given a folder returns a list with the path of files
        # without the part given by the pwd command
        f = os.popen('find ' + directory)
        l2 = []
        for line in f:
            fields = line.strip().split()
            if not (os.path.isdir(fields[0])):
                l2.append(self.drop_pwd(fields[0]))
        return l2

    def int2gender(self, int):
        # given an integer returns the gender coded
        # TODO: ISO/IEC 5218 proposes a norm about coding gender:
        # ``0 as not know'',``1 as male'', ``2 as female''
        # and ``9 as not applicable''
        if (int == 0):
            gender = "female"
        elif (int == 1):
            gender = "male"
        else:
            gender = "unknown"
        return gender

    def number_or_zero(self, x):
        # given the variable x returns a number or zero
        # if x is not a number
        try:
            num = int(x)
        except ValueError:
            num = 0
        return num

    def round_and_not_zero_division(self, x, y):
        # given x and y returns the division rounded
        # or zero if x or y is zero
        if ((x == 0) and (y == 0)):
            return 0
        elif (y == 0):
            return 0
        else:
            division = x / y
            return (round(division, 2))

    def count_alfa(self, s):
        # given s returns the number of alfanum chars
        num = 0
        for i in s:
            char = i.isalpha()
            if char:
                num = num + 1
        return num

    def initial_letters(self, s):
        # returns true if the string seems initial from a full name
        # only considering initials with two letters
        # WARNING: in some languages, for example, Chinese we can
        # find names as Lv being a name and not initials
        bool0 = False
        if (self.count_alfa(s) <= 2):
            match = re.search(r'(([A-Z][\.| ]){1,2})|([A-Z]{2})', s)
            if match:
                bool0 = True
            else:
                bool0 = False
        else:
            match = re.search(r'^[A-Z][\.| ]', s)
            if match:
                bool0 = True
            else:
                bool0 = False
        return bool0

    def init_dicc_names_from_file(self, path, name_position):
        # first step processing orig files given a csv file
        # returns a dictionary with the names set in the file
        with open(path) as csvfile:
            reader = csv.reader(csvfile, delimiter=',', quotechar='|')
            dicc = {}
            for row1 in reader:
                # to set the dicc about names
                try:
                    name = row1[name_position]
                    external = [" ", "'", '"']
                    name = self.drop_all_external_symbols(name, external)
                    name = name.capitalize()
                    if (not (name in dicc.keys()) and (name != "")):
                        dicc[name] = {}
                except IndexError:
                    print("The program has troubles with the array indexes")
        csvfile.close()
        return dicc

    def init_dicc_names_and_years(self, path, column_name,
                                  from_year, until_year):
        # given a csv file, a column name position, and a range of years
        # returns a dictionary with values set to zero
        dicc = {}
        dicc = self.init_dicc_names_from_file(path, column_name)
        for d in dicc.keys():
            if (from_year < until_year):
                i = from_year
            while (i <= until_year):
                dicc[d][i] = {}
                dicc[d][i]["males"] = 0
                dicc[d][i]["females"] = 0
                i = i + 1
        return dicc

    def fill_dicc_names_and_years(self, inputpath,
                                  year_position, name_position):
        # a csv file is dumped in a dictionary
        d0 = self.find_max_and_min_in_column(inputpath, year_position)
        d1 = {}
        mi = d0["min"]
        ma = d0["max"]
        d1 = self.init_dicc_names_and_years(inputpath, name_position, mi, ma)
        for i in d1.keys():
            males = 0
            females = 0
            for j in d1[i].keys():
                if (d1[i][j]["females"] == 0):
                    num = 0
                else:
                    num = d1[i][j]["females"]
                females = females + int(num)
                if (d1[i][j]["males"] == 0):
                    num = 0
                else:
                    num = d1[i][j]["males"]
                males = males + int(num)
            d1[i]["females"] = females
            d1[i]["males"] = males
        return d1

    def dump_name_and_quantity_in_dicc(self, inputpath, posname,
                                       posquant, *args, **kwargs):
        # Dumping names and quantity from csv file in a python dictionary
        # csv delimiter (example: ';')
        delimiter = kwargs.get('delimiter', '|')
        # dictionary where the data are dumped
        dicc = kwargs.get('dicc', {})
        # filter_pos is about csv position
        filter_pos = kwargs.get('filter_pos', 0)
        # filter_char is about the gender char (example: 'F')
        filter_char = kwargs.get('filter_char', '')
        quotechar = kwargs.get('quotechar', '"')
        sum_bool = kwargs.get('sum_bool', True)
        # sometimes, we can find names such as, joh1n, we need remove the number
        delete_numbers_in_name = kwargs.get('delete_numbers_in_name', False)
        with open(inputpath) as csvfile:
            r = csv.reader(csvfile, delimiter=delimiter, quotechar=quotechar)
            for row in r:
                try:
                    num = self.number_or_zero(row[posquant])
                    name = row[posname]
                    name = name.upper()
                    name = self.drop_all_external_symbols(name,
                                                          ["'", '"', ",", " ", "-", "<"])
                    if (delete_numbers_in_name):
                        name = self.drop_numbers_in_string(name)
                    if not(name == ''):
                        if (filter_char == ''):
                            if not(self.initial_letters(name)):
                                if (sum_bool and (name in dicc.keys())):
                                    val = dicc[name]
                                    dicc[name] = int(val) + int(num)
                                else:
                                    dicc[name] = int(num)
                        else:
                            if (row[filter_pos] == filter_char):
                                if not(self.initial_letters(name)):
                                    if (name in dicc.keys()):
                                        val = dicc[name]
                                        dicc[name] = int(val) + int(num)
                                    else:
                                        dicc[name] = int(num)
                except IndexError:
                    print("The program has troubles with the array indexes")
        return dicc

    def simple_dicc_to_file(self, dicc, path):
        # Dumping a python dictionary done with
        # dump_name_and_quantity_in_dicc in a file
        outfile = open(path, 'w')
        for i in dicc.keys():
            name = self.drop_white_space_around(str(i))
            name = self.drop_external_quotes(name)
            name = name.capitalize()
            line = name + "," + str(dicc[i]) + "\n"
            str1 = str(i) + ","
            str1 = str1 + str(dicc[i]) + "\n"
            outfile.write(str1)
        return 1

    def is_json(self, myjson):
        # Given a path returns if exist a file that is a json file
        with open(myjson, encoding='utf8') as f:
            text = f.read().strip()
        try:
            json_object = json.loads(text)
        except ValueError as e:
            return False
        f.close()
        return True

    def is_csv(self, mycsv, *args, **kwargs):
        # Given a path returns if exist a file that is a csv file
        delimiter = kwargs.get('delimiter', ',')
        boolean = False
        if (self.is_json(mycsv)):
            boolean = False
        else:
            with open(mycsv) as f:
                reader = csv.reader(f, delimiter=delimiter)
                try:
                    for row in reader:
                        boolean = True
                except csv.Error as e:
                    return False
        return boolean

    def check_connection(self, url, *args, **kwargs):
        # Check connection
        timeout = kwargs.get('timeout', 3)
        error_message = kwargs.get('error_message', True)
        bool0 = False
        try:
            r1 = requests.get(url, timeout=timeout)
            r1.raise_for_status()
            if r1.text:
                bool0 = True
        except requests.exceptions.ConnectionError as errc:
            if error_message:
                print("There are not network connection")
        return bool0
