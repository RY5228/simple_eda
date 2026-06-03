#!/usr/bin/python

import os

design = 'openc910-1'
path = os.getcwd() + '/results/' + design + '/db'
files = os.listdir(path)

for f in files:
    if f.endswith('db'):
        print(path + '/' + f + ' \\')
