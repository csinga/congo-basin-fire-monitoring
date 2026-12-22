# Tracing fire from orbit

Congo Basin · 2006, 2010 and 2016

The same landscape looks different in an active fire layer and a later image of the burn scar.

I compared historical satellite scenes, fire detections and mapped classes such as forest, water, cloud and burned land. The detailed images show conditions at three dates. I use repeated detections to flag areas for review and keep those counts separate from estimates of burned hectares.

[![Mapped fire extent, detection intensity and satellite image details at three dates](https://csinga.github.io/previews/forest-fires.jpg)](https://csinga.github.io/media/forest-fires.jpg)

[Portfolio study](https://csinga.github.io/projects/fire/) · [Plate 1](https://csinga.github.io/media/forest-fires.jpg)

## Reproducible example

The map above comes from my portfolio. I wrote the Python example below with synthetic inputs to make the method inspectable. Its output describes the sample only.

After filtering, three observations in the first grid cell reduce to two distinct days. The peak stays at 30 MW.

## Run the example

The example uses only the Python 3.11+ standard library. Run these commands from the repository root.

```sh
python recurrence.py
python recurrence.py example.json -o report.json
python -m unittest -v
```

[Sample input](example.json) · [Example output](result.json) · [Implementation](recurrence.py) · [Tests](test_recurrence.py)

## How it works

Rows hold ISO date, projected x and y in metres, fire radiative power in MW and confidence on a 0 to 100 scale. After the confidence screen, keep the maximum power per cell per date. Sort by number of observed days and peak power. The grid origin is (0, 0).

## Interpretation and limits

Repeated observations can come from the same event. Cells on a grid boundary may separate related detections. This historical analysis is unsuitable for live warning or emergency decisions.

Author · Cedric Singa
