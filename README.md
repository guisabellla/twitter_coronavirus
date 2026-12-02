# Coronavirus twitter analysis

This is a research and analysis on geotagged tweets sent in year 2020 with Coronavirus related hashtags. It investigated how coronavirus related discussions varied across languages, geographical locations, and time during the year. I used a MapReduce data processing pipeline implemented with Python to analyze the collection of data, and approximately 1.3 billion of tweet records are processed.

## Method: MapReduce

| Step | Program | Purpose
| --- | --- | --- |
| Map | `src/map.py` | process individual daily datasets and count how hashtags are used by language and country |
| Parallel execution | `run_maps.sh` | launch mapping processes for the entire year, using `nohup` and `&` so the process could run in the background even when logged out |
| Reduce | `src/reduce.py` | add daily results together into annual totals |
| Visualize | `src/visualize.py`, `src/alternative_reduce.py` | generate language and country bar graphs or generate graphs that show daily counts that visualize change in trends |

## My Implementation

This project tracks 17 hashtags including coronavirus related hashtag in Korean, Japanese, and Chinese. The substring matching of hashtag is *case-sensitive*, which means `#Coronavirus` and `#coronavirus` are treated as different strings. Matching is based on substrings instead of exact hashtag boundaries, so a tweet containing `#coronavirus` will also contribute to counting towards `#corona`. Matching tweet is counted in this project instead of individual occurrences. If a tweet contains the same hashtag multiple times, it only count once to the search term.
The project handles tweets that lack country information. If the tweet analyzed has missing or empty country code, missing `place` field, or `place` field contains `None`, they are all retained in `unknown` category. The mapper of this project initializes dictionaries for all tracked hashtags, therefore for time series analysis the hashtags that are used 0 times in earliest days of year 2020 can be represented as 0.

## Data Validation

The mapper was tested on small samples and a complete daily dataset before processing all 366 daily archives in 2020. The language and country dictionaries were verified to contain identical total tweet counts and hashtag counts. 

## Results

5 graphs are generated in total, 4 are bar graphs that answer in which languages or which countries are the coronavirus related hashtags used. 1 is a line graph that answers how did hashtag usage change throughout year 2020. Language and country are analyzed separately. 

### Graph 1: #coronavirus by language

This Graph displays the ten languages with the highest number of tweets containing `#coronavirus` throughout year 2020. 
![coronavirus-language](img/coronavirus-language.png)

### Graph 2: #coronavirus by country 

This graph displays the ten countries associated with the highest numbers of tweets containing `#coronavirus`.
![coronavirus-country](img/coronavirus-country.png)

### Graph 3: Korean coronavirus hashtag by language

This graph examines the usage of `#코로나바이러스`, the Korean coronavirus hashtag.
![coronavirus-korean-language](img/coronavirus-korean-language.png)

### Graph 4: Korean coronavirus hashtag by country

This graph examines the geographical distribution of the same Korean hashtag.
![coronavirus-korean-country](img/coronavirus-korean-country.png)


### Graph 5: Daily tweets with each hashtag in 2020

This graph displays daily usage of three frequently used coronavirus related hashtags throughout the year.
![daily tweets hashtag trends 2020](img/hashtag-trends.png)
