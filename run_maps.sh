#!/bin/bash

mkdir -p outputs
mkdir -p logs

for file in "/data/Twitter dataset"/geoTwitter20-*.zip
do
    name=$(basename "$file" .zip)
    nohup python3 -u src/map.py "$file" > "logs/$name.log" 2>&1 &
done

wait
