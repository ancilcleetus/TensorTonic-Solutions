## Why start with a baseline?

A baseline is the simplest forecast that could be reasonable. Hyndman and Athanasopoulos, in Forecasting, Principles and Practice, suggest comparing every new method with simple benchmarks such as the naive and seasonal naive forecasts, because a complicated method that cannot beat them is not worth using.

## Why seasonal naive is hard to beat for electricity

Demand follows people. Lights, offices, shops and air conditioners switch on and off at similar times every day, so the shape of yesterday is a very good guess for the shape of today. In the notebook, the daily seasonal naive forecast misses by about 3 percent of the average demand, and a weekly seasonal naive forecast does worse on this data set because the week has only a weak pattern.