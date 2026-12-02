import zipfile, json, sys
import itertools
import os
from collections import Counter
from collections import defaultdict

import argparse
parser = argparse.ArgumentParser()
parser.add_argument("filename")
parser.add_argument("--numdp", type=int)
parser.add_argument("--output_dir", default="outputs")
args = parser.parse_args()

# load from file
hashtags = []
with open('hashtags', encoding='utf-8') as f:
    for line in f:
        hashtags.append(line.strip())

lang_counter = defaultdict(lambda: Counter())
country_counter = defaultdict(lambda: Counter())

print(f"args.filename={args.filename}")

with zipfile.ZipFile(args.filename) as z:
    for name in z.namelist():
        print('name=', name)
        with z.open(name) as f:
            for i, line in itertools.islice(enumerate(f), args.numdp):
                if args.numdp is not None:
                    print(f"i={i}")
                data = json.loads(line)
                text = data['text']
                #print(f"text={text}")
                lang = data['lang']
                counter = lang_counter[lang]
                counter['_all'] += 1

                place = data.get('place')

                if place is not None:
                    country = place.get('country_code')
                else:
                    country = None

                if not country:
                    country = 'unknown'

                counter_country = country_counter[country]
                counter_country['_all'] += 1

                # search hashtags
                for hashtag in hashtags:
                    if hashtag in text:
                        counter[hashtag] += 1
                        counter_country[hashtag] += 1


# need two counters, one for languaes and one for countries
print(f"lang_counter={lang_counter}")

# reorganize the results
output = defaultdict(lambda: Counter())

output['_all'] = Counter()

for hashtag in hashtags:
    output[hashtag] = Counter()

for lang in lang_counter:
    for hashtag in lang_counter[lang]:
        output[hashtag][lang] = lang_counter[lang][hashtag]

output_country = defaultdict(lambda: Counter())

output_country['_all'] = Counter()

for hashtag in hashtags:
    output_country[hashtag] = Counter()

for country in country_counter:
    for hashtag in country_counter[country]:
        output_country[hashtag][country] = country_counter[country][hashtag]

# save results
os.makedirs(args.output_dir, exist_ok=True)

filename = os.path.basename(args.filename)
filename = os.path.splitext(filename)[0]

with open(args.output_dir + '/' + filename + '.lang', 'w') as f:
    json.dump(output, f)

with open(args.output_dir + '/' + filename + '.country', 'w') as f:
    json.dump(output_country, f)
