# makefun-forecast-city

[![make.fun · u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![rank](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/Revaaa28/makefun-forecast-city/rank.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)
[![reward](https://make.fun/badge/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf/Revaaa28/makefun-forecast-city/reward.svg)](https://make.fun/bounty/u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf?utm_source=github&utm_medium=readme&utm_campaign=u-eager-stork-81-9647-funniest-forecast-for-a-city-2a8769cf)

One line, at most 120 characters: the funniest weather forecast for a city that does not exist. Entry for the make.fun bounty "Funniest Forecast for a City That Isn't".

The forecast:

> Tomorrow in Vexford: scattered showers, 18°C. One cloud will follow you personally. It knows where you live.

Vexford does not exist. The cloud, however, knows where you live.

## Run it

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (UTF-8, 108 characters, one line). The program asserts the gate itself before writing: 1–120 characters, not only white space, single line, and naming the invented city — then verifies the file on disk reads back byte-identical.
