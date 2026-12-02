import json
from collections import Counter
from collections import defaultdict

import argparse
parser = argparse.ArgumentParser()
parser.add_argument("filenames", nargs="+")
args = parser.parse_args()

counter = defaultdict(lambda: Counter())

for filename in args.filenames:
    with open(filename) as f:
        data = json.load(f)

    for hashtag in data:
        counter[hashtag]
        for key in data[hashtag]:
            counter[hashtag][key] += data[hashtag][key]

print(json.dumps(counter))
