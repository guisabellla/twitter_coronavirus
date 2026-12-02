#!/usr/bin/env python3

# command line args
import argparse
parser = argparse.ArgumentParser()
parser.add_argument('--input_path',required=True)
parser.add_argument('--key',required=True)
parser.add_argument('--percent',action='store_true')
args = parser.parse_args()

# imports
import os
import json
from collections import Counter,defaultdict
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# open the input path
with open(args.input_path) as f:
    counts = json.load(f)

# normalize the counts by the total values
if args.percent:
    for k in counts[args.key]:
        counts[args.key][k] /= counts['_all'][k]

# print the count values
items = sorted(counts[args.key].items(), key=lambda item: (item[1],item[0]), reverse=True)
for k,v in items:
    print(k,':',v)

# select top 10
items = items[:10]
items = items[::-1]

keys = []
values = []

for k,v in items:
    keys.append(k)
    values.append(v)

if args.input_path.endswith('.lang'):
    category = 'Language'
else:
    category = 'Country'

hashtag_name = args.key[1:]
title = args.key

if args.key == '#코로나바이러스':
    hashtag_name = 'coronavirus-korean'
    title = 'Coronavirus (Korean hashtag)'

# create graph
plt.figure(figsize=(9, 5))
plt.bar(keys, values)
plt.xlabel(category + ' code')

if args.percent:
    plt.ylabel('Fraction of tweets')
else:
    plt.ylabel('Number of tweets')

plt.title(title + ' by ' + category.lower() + ' in 2020')
plt.tight_layout()

plt.savefig('img/' + hashtag_name + '-' + category.lower() + '.png',
            dpi=150)
plt.close()
