# Reading Horizon

[Back to Horizon](../README.md) · [Open Tableau Public](https://public.tableau.com/app/profile/shashank.pabitwar/viz/Horizon_17975534448480/Horizon)

## Which objects count?

The December 17, 2026 snapshot includes 35,418 Earth-orbit records without a recorded decay date. Each catalog ID counts once. Another 15 docked objects can be found in the dashboard. They share their host’s position and are excluded from the total. Small fragments that never received a catalog ID are outside this count.

**Status unknown** means a satellite’s operating status is uncertain. **Unclassified** means its object type is unknown. Country, organization, and program filters can overlap. The country listed for a satellite can differ from the country where the rocket launched.

## What do the dots mean?

The globe uses [CelesTrak orbital elements](https://celestrak.org/NORAD/elements/) and [satellite.js](https://github.com/shashwatak/satellite-js) to estimate positions using SGP4. The display interpolates between estimates, compresses heights, and enlarges markers. Crowded views sample up to 2,400 objects. Some markers are behind Earth or beyond the current view.

The clock starts in accelerated replay. **Now** works within 24 hours of the snapshot. The data does not refresh automatically. Position estimates can drift and are unsuitable for navigation.

## Where did it launch?

The launch records come from [Jonathan McDowell’s General Catalog of Artificial Space Objects](https://planet4589.org/space/gcat/) (GCAT, CC BY). A match uses the launch portion of the international designator and the launch date. An origin may be a pad, site, launch area, or release area. A blank means the dashboard has no matching information.

The illustrated ascent transitions to an orbit estimate from the snapshot. The animation simplifies the path, timing, size, and orientation. The [ISS timeline](../data/iss-flights.csv) uses launch dates in UTC. Installation often happened later. A partner may have supplied hardware, funds, or crew.

## Inside the workbook

Open [Horizon.twbx](../tableau/Horizon.twbx) in Tableau with internet access. To inspect the data separately, open a copy of the package as a ZIP archive and look in `Data/` for `Orbit.csv` and `Orbit.hyper`.

| Fields in Orbit.csv | Meaning |
|---|---|
| CatalogID, ObjectName, ObjectType | Identifier, catalog name, and dashboard category |
| CountryOrGroup, ListedOrganization, Program | Catalog attribution and available organization or program details. Ownership records can be historical. |
| PeriodMinutes, InclinationDegrees, MeanMotionRevPerDay | Orbit duration, tilt relative to the equator, and revolutions per day |
| OrbitEpochUTC | Reference time for the orbital elements used in the replay |
| LaunchID, LaunchDate, Rocket, LaunchAgency | Launch event and vehicle. Multiple records can share a launch ID. |
| LaunchSite, LaunchPad, LaunchLongitude, LaunchLatitude | Recorded origin, with coordinates in decimal degrees |
| CatalogShape | A short description of the object’s shape when available |

The [validation script](../scripts/validate.py) compares all 19 CSV fields against the data in the web page, checks unique IDs, launch coordinates and workbook links, and verifies the two summary files. Use `python3 scripts/validate.py --write` to regenerate the summaries from this release. The checks measure internal consistency. They do not certify orbit accuracy.

## Credits

- [CelesTrak satellite catalog](https://celestrak.org/satcat/) and [country and agency codes](https://celestrak.org/satcat/sources.php)
- [GCAT launch records](https://planet4589.org/space/gcat/web/launch/lcols.html) and [object details](https://planet4589.org/space/gcat/web/cat/cols.html) by Jonathan McDowell
- NASA’s [station assembly history](https://www.nasa.gov/international-space-station/international-space-station-assembly-elements/) and [Zarya profile](https://www.nasa.gov/international-space-station/zarya-module/)
- [Natural Earth](https://www.naturalearthdata.com/) for boundaries and cities. Launch-area colors adapted from [ESA WorldCover 2021 v200](https://esa-worldcover.org/en/data-access) © ESA WorldCover project 2021, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- [NASA Blue Marble with clouds](https://svs.gsfc.nasa.gov/3615/) by Greg Shirah using Blue Marble imagery from Reto Stöckli and CPC global cloud data, plus [NASA Black Marble 2016](https://science.nasa.gov/earth/earth-observatory/earth-at-night/maps/) for city lights. Clouds and lighting are historical and independent of the replay clock.
