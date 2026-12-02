import argparse
parser = argparse.ArgumentParser()
parser.add_argument("hashtags", nargs="+")
args = parser.parse_args()
import os
import json
import glob
from datetime import datetime
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.dates as mdates


filenames = sorted(glob.glob('outputs/*.lang'))
dates = []
counts = {}


for hashtag in args.hashtags:
    counts[hashtag] = []


for filename in filenames:
    with open(filename) as f:
        data = json.load(f)
    name = os.path.basename(filename)
    date = datetime.strptime(name, 'geoTwitter%y-%m-%d.lang')
    dates.append(date)
    for hashtag in args.hashtags:
        total = sum(data[hashtag].values())
        counts[hashtag].append(total)


plt.figure(figsize=(12, 6))


for hashtag in args.hashtags:
    plt.plot(dates, counts[hashtag], label=hashtag)


plt.xlabel('Date')
plt.ylabel('Number of tweets per day')
plt.title('Daily tweets with each hashtag in year 2020')
plt.legend()
plt.gca().xaxis.set_major_locator(mdates.MonthLocator())
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%b'))
plt.xlim(dates[0], dates[-1])
plt.tight_layout()
plt.savefig('img/hashtag-trends.png', dpi=150)
plt.close()
