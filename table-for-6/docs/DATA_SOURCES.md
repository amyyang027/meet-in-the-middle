# Where our data comes from (and why)

Until our own survey comes back, every test instance is generated. The point of this page is that
**no number in the generator is made up when a real one exists**. Each section says what we use,
where it comes from, why it is a reasonable stand-in, and a line you can say in the video.
The frozen numbers live in `t6/calib.py`; the generator is `t6/data.py`.

---

## The one-sentence version (for the video)

> "We didn't invent our guests. They're resampled from about 60,000 real San Francisco OkCupid
> profiles, they live where the Census says young adults live, they eat at real restaurants from
> OpenStreetMap, they drive at TomTom's measured Friday-night speeds, and they flake at the rate
> real paid events see."

---

## 1. Who signs up: OkCupid profiles (Kaggle / JSE)

- **Data:** 59,946 public OkCupid profiles of people within 25 miles of San Francisco, released for
  teaching by Kim & Escobedo-Land, *Journal of Statistics Education* (2015, revised 2021). It is also
  one of the most-used Kaggle datasets ("OkCupid Profiles"). Source: github.com/rudeboybert/JSE_OkCupid
- **What we take:** age and sex (jointly), how often they drink, income (or the median income for
  their job when they hide it, which 80% do), diet, and their ten free-text essays.
- **How it enters the model:**
  - age and gender of user i: drawn together from the real age-by-sex counts (ages 21 to 45, mean 30, 60% men)
  - bar rating: "not at all / rarely / socially / often / very often" becomes 1 to 5 (75% say "socially")
  - budget tier ($ / $$ / $$$): income at most $40k, $50k to $80k, $100k and up (39% / 54% / 7%)
  - interest vector **h**_i: 15 tags found by keyword in a real person's essays (for example
    "hiking, backpacking, camping" means Hiking). A guest inherits one real person's *whole* tag set,
    so tags co-occur the way they do in real people.
  - cuisine ratings: a cuisine named in "favorite food" or "six things I could never do without" gets 5 of 5
  - cafe rating: 5 if the essays mention coffee or cafes
  - vegetarians (12% of men, 22% of women) mark burgers and steak down
- **Why it is reasonable:** Table for 6 is for adults in SF who want to meet new people. That is
  almost exactly who fills out an OkCupid profile. It is also *local*: same city, same age range.
- **Honest caveats:** it is from the 2010s, it skews male (60%), and ages carry a little privacy
  noise. The essays are shuffled in the public release, so interests are drawn independently of age.
  The male skew actually stress-tests our gender rule (no table with more than 4 of 6 one gender).
- **Video line:** "Our fake guests are built from real ones: 60,000 San Franciscans who described
  their Friday nights and favorite foods on OkCupid."

## 2. Where they live: U.S. Census (ACS 2020-2024)

- **Data:** American Community Survey 5-year estimates by ZIP code, table B01001 (age by sex) and
  B25044 (vehicles per household), via censusreporter.org.
- **How it enters the model:** each neighborhood's weight is its number of residents aged 21 to 44
  (from 9,277 in North Beach to 40,454 across Berkeley's ZIPs).
- **Why:** dinner-with-strangers users are young adults, so we weight by young adults, not total population.
- **Video line:** "Guests live where the Census says 21-to-44-year-olds actually live."

## 3. Do they drive? Census car ownership + SFMTA mode share

- **Data:** share of households with no car (ACS B25044) and the SFMTA Travel Decision Survey,
  where 54% (2019) to 62% (2021) of SF trips were by private car or Uber/Lyft.
- **How:** P(drive) in a neighborhood is proportional to its car-owning household share, scaled so
  the city-wide average is 58%. Result: 40% in North Beach (49% of households have no car) up to
  69% in Temescal.
- **Video line:** "In North Beach half the households don't own a car, so our North Beach guests mostly take Muni."

## 4. Where they eat: OpenStreetMap

- **Data:** OpenStreetMap restaurants, cafes, bars and pubs within 1 km of each neighborhood center
  (Overpass API, Dec 2026): 1,396 places. The 96 named venues in `t6/venues.py` are real places from the same source.
- **How:** neighborhoods are weighted by how many places they have (306 around the Mission, 21 in the
  Outer Sunset), and the venue type mix is the real one: 62% restaurants, 22% cafes, 16% bars.
  The cuisine mix for restaurants is also from OSM cuisine tags.
- **Why not Yelp?** The Yelp Open Dataset on Kaggle does not include the Bay Area (it covers a
  handful of other metros), so OpenStreetMap is the best free source with real locations here.
- **Caveat:** OSM rarely records price, so price tier is estimated by kind of place (cafes, taquerias
  and burger spots are $, everything else $$). Table capacity (1 or 2 tables per slot) is an assumption.

## 5. Getting there: TomTom, BART, Muni, the bridge toll

- **Driving speed:** TomTom Traffic Index 2025, San Francisco, hour-by-weekday data. In the city:
  18.5 km/h Friday 7pm, 19.9 km/h Saturday 11am, 18.7 km/h Saturday 7pm. On the metro network
  (freeways and the bridge): 33.6, 35.3 and 34.0 km/h.
- **Road distance:** 1.2 times the straight-line distance, the U.S. circuity factor from Ballou,
  Rahardja & Sakai (2002), *Transportation Research Part A*.
- **Transit:** Muni buses average 8.2 mph (13.2 km/h, SF Transit Report Card 2018); BART averages
  35 mph including stops (56 km/h, bart.gov). We add 10 minutes (Muni) or 20 minutes (BART) to walk to
  the stop and wait; those two numbers are our assumption.
- **Toll:** $8.50 westbound on the Bay Bridge (BATA, effective Jan 1, 2026). Eastbound is free, so
  only East Bay drivers heading into SF pay.
- **Parking:** 6 minutes to park and walk in (assumption).
- **Video line:** "Friday at 7pm, San Francisco traffic moves at 18.5 km/h. That's TomTom's number,
  not ours, and it's why the model hates sending you across the bridge."

## 6. Will they show up? Event check-in data

- **Data:** PheedLoop Event Data Lab Report #05 (April 2026), check-ins at 1,070+ events. Median
  no-show: 17% for paid events, 28% for free ones; paid events stay at 15-18% at every size.
- **How:** Table for 6 charges for a seat, so each guest's show-up probability phi_i ~ Beta(8.3, 1.7):
  mean 0.83 (the paid-event median), standard deviation 0.11 so some guests are flakier than others.
- **Video line:** "One in six people who pay for an event still don't come. That's why tables of four are risky."

## 7. When are they free? American Time Use Survey

- **Data:** BLS ATUS 2025: 30% of employed people work on an average weekend day.
- **How:** about 70% of guests are free Saturday late morning. Friday and Saturday 7pm (60% and 65%)
  are our assumption.

## 8. Gender: Pew Research

- **Data:** Pew (2022): 3.0% of adults under 30 are nonbinary, much less among 30 to 49.
- **How:** 2% of guests are nonbinary; the rest follow OkCupid's men/women split.

---

## Still assumptions (the survey replaces these)

| Input | Current value | Why we have no source |
|---|---|---|
| Slot preference (how much you *like* each slot) | uniform random | personal taste, only a survey can tell |
| Asks for a same-gender table | 12% | no public data for this product |
| Evening availability | 60-65% | ATUS covers work, not social plans |
| Minutes to reach transit / to park | 10-20 / 6 | rule of thumb |
| Tables per venue per slot | 1 or 2 | depends on deals with venues |
| Venue price tier | by kind of place | OSM rarely records price |

## Model weights are choices, not data

The weights w, beta, lambda_d, lambda_tau and M are *value judgments* (how many minutes of travel is a
cuisine you love worth?). We do not pretend they come from data; Experiment 3 sweeps lambda_d to show how
the answer changes.
