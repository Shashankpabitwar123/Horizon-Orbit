# Horizon

**What’s orbiting Earth? Only half of the 35,418 objects in this snapshot were active satellites.**

I built Horizon to see what else was up there. Pick a dot to follow an object, trace a launch from its recorded origin, or watch the International Space Station take shape one flight at a time.

**[Open the live Tableau dashboard](https://public.tableau.com/app/profile/shashank.pabitwar/viz/Horizon_17975534448480/Horizon)** · **[Explore the web version](https://shashankpabitwar123.github.io/Horizon-Orbit/)** · **[Download the Tableau workbook](https://github.com/Shashankpabitwar123/Horizon-Orbit/raw/refs/heads/main/tableau/Horizon.twbx)**

[![Horizon shows objects above Earth and counts for six categories, from active satellites to debris.](docs/images/tableau-dashboard.jpg)](https://public.tableau.com/app/profile/shashank.pabitwar/viz/Horizon_17975534448480/Horizon)

*Try Whole Earth and Night to see city lights. Select Debris at the bottom to see how its orbits compare with those of active satellites.*

## What I found

In the December 17, 2026 catalog, **17,609 objects were active satellites**. Debris alone accounted for **12,532 objects**, a little over one in three.

| Object type | In the catalog | With estimated positions |
|---|---:|---:|
| Active satellites | 17,609 | 16,938 |
| Debris | 12,532 | 10,002 |
| Rocket bodies | 2,311 | 2,193 |
| Inactive satellites | 1,480 | 551 |
| Satellites with unknown status | 1,478 | 963 |
| Unclassified objects | 8 | 0 |
| **Total** | **35,418** | **30,647** |

Why are there fewer dots than records? I had enough orbital data for about 96% of active satellites and just 37% of inactive ones. The globe also samples crowded groups. Use the counts below the globe to compare group sizes.

## How the project came together

### 1. Connect the records

I used Python to match the [CelesTrak catalog](https://celestrak.org/satcat/) with orbital data by catalog ID. I then matched launch dates and identifiers to [Jonathan McDowell’s GCAT](https://planet4589.org/space/gcat/) to find where objects began their journeys. I found a launch origin for **35,112 objects**. Several objects can share the same launch.

### 2. Follow an object

Choose a country or network, then select **Follow one**. The globe shows the object’s estimated location, altitude, speed, and time per orbit. **Watch launch** illustrates liftoff from a recorded origin when one is available. For debris, that launch belongs to the original spacecraft or rocket. The breakup may have happened years later.

### 3. Tell the station’s story

The first chapter follows Zarya from Baikonur, Kazakhstan. Two weeks later, Endeavour carried Unity from Florida. I connected [42 selected flights](data/iss-flights.csv) so you can see what each added to the station. Choose **ISS → How the ISS was built** to play the sequence or jump to a chapter.

[![The illustrated space station above Earth, with a chapter selector for the 42 flights.](docs/images/iss-assembly.jpg)](https://shashankpabitwar123.github.io/Horizon-Orbit/)

## How it runs

| Tool | What it does |
|---|---|
| Python | Prepares the records and checks the workbook against the dashboard |
| JavaScript and satellite.js | Estimate positions from orbital elements during replay |
| WebGL and Canvas | Draw Earth, orbit trails, launch scenes, and the station |
| GitHub Pages and Tableau Public | Host the [interactive page](index.html) and embed it in the [Tableau workbook](tableau/Horizon.twbx) |

The workbook includes a CSV and a Hyper extract. The animated globe runs in the browser and needs an internet connection inside Tableau. The replay uses a dated snapshot. Launch paths, spacecraft models, and lighting are illustrative.

## Explore the work

- [Coverage by object type](data/coverage.csv) and [ISS flight timeline](data/iss-flights.csv)
- [Data sources, definitions, and limitations](docs/data-guide.md)
- [Validation script](scripts/validate.py) — run `python3 scripts/validate.py` from the repository root to check the packaged records and both tables. Python’s standard library is enough.

**Built by Shashank Pabitwar.**
