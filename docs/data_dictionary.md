# data dictionary

## target

```
pace
```

## columns


```
event_id
event_name (kept for readability)
event_date 
modality_id
athlete_name
gender
category
distance_km
year
```

## filters

```
is_pcd
```

## leakage


```
overall_position
gap
finish_time
```

## useless


```
modality_is_pcd (is_pcd covers it)
event_slug
month
day
team
bib
raw_category_name (distance_km covers it better)
day_of_week
city
city_id
state
state_abbreviation
state_id
is_holiday
raw_row_id
```

## generated

```
tag
```
