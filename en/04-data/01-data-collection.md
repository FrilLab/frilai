# Data collection

[한국어](../../ko/04-data/01-data-collection.md) · **English**

← 03-11 Optimization · [Part 04](README.md) · [04-02 Data cleaning →](02-data-cleaning.md)

## Learning objectives

After this chapter you will be able to:

- name the population, the sampling frame and the sample of a collection plan
- draw a simple random sample and a stratified sample, and say what each can and cannot fix
- keep only the records whose consent covers your purpose
- record the source, method, consent and license of data at the time you collect it
- say what a license such as CC BY 4.0 asks of you, and what it does not settle

## Prerequisites

- [02-02 Python data structures](../02-programming/02-python-data-structures.md)

## Compute and environment

| Tier | Hardware | Time | Downloads |
|---|---|---|---|
| T0 (Python standard library only) | Any computer that runs Python 3.10 or later; a central processing unit (CPU) only | About 35 minutes of reading plus exercises (an estimate) | None beyond the Python interpreter |

## Before you start

Use the Python setup from [00-02](../00-orientation/02-how-machines-learn.md#open-a-terminal-and-check-python). Make a folder with `mkdir frilai-04-01` and then `cd frilai-04-01`, and run each file with `python3 <file name>` (on Windows, `py <file name>`). All the people and numbers in this chapter are made up.

## Motivation and intuition

A model learns from the examples you give it, and from nothing else. Suppose you want to know how many books the members of a library read, and you ask only the people who are at the desk on a weekday morning. People who live far away, or who work during the day, are hardly there. Your numbers describe the people you happened to meet, not all the members.

No later step can bring back people you never asked. Some other choices are just as hard to undo:

- **What may you use it for?** If people agreed to a survey and not to training a model, you cannot add their agreement afterwards without asking them again.
- **Where did it come from?** A file with no note about its source and license often cannot be used safely a year later.

So the plan comes before the collecting.

## Key terms

- dataset
- population
- sample
- sampling frame
- sampling bias
- simple random sample
- stratified sample
- personal data
- consent
- license

## Concepts and definitions

### Where data comes from

A **dataset** is a collection of records that you use together. The records usually come from one of these sources:

| Source | Example | Question to ask first |
|---|---|---|
| You ask people | a survey form | What did they agree to? |
| You measure or log | sensor readings, visits to your own site | Do the people concerned know? Is any of it about a person? |
| Someone else publishes it | a public dataset | What license does it carry, and who made it? |
| You copy it from web pages | posts, reviews | Who holds the rights, and do the site's terms and the law allow it? |

A page that anyone can read is **publicly visible**. That does not make it free to copy or to use for training.

### Population, frame and sample

> **Definition: population, sample and sampling frame**
> The population is the whole group you want to say something about. A sample is the part of it that you actually collect. A sampling frame is the list, or the procedure, from which the sample is drawn.

Collecting from every member of a population usually costs too much or is impossible, so we collect a sample that should have the same characteristics as the population (Illowsky & Dean, 2023). The frame matters: a person who is not in it has no chance of being chosen. If your frame is the list of people who installed a phone application, members without a phone are outside it, however many names you draw.

> **Definition: sampling bias**
> Sampling bias arises when some members of the population are less likely to be chosen than the way you treat the data assumes. Conclusions about the population can then be wrong (Illowsky & Dean, 2023).

### Ways to choose

The first two methods below use chance. The third does not (Illowsky & Dean, 2023).

- **Simple random sample** of size $n$: every group of $n$ members is equally likely to be chosen.
- **Stratified sample**: split the population into groups called strata, then take a random sample inside each group.
- **Convenience sample**: take whoever is easy to reach. It can be badly biased.

> **Simplification:** Other designs, such as cluster and systematic sampling, and the calculation of how uncertain an estimate is, are left out. Uncertainty is covered in 03-08, and bias in data in 04-05.

### Consent and personal data

> **Definition: personal data**
> Personal data is information about a living person who is identified or can be identified, directly or in combination with other information. Laws give their own exact wording (European Union, 2016; Republic of Korea, 2026a).

**Consent** is a person's agreement to a stated use of their data. It is not a box that covers everything. The European Union's General Data Protection Regulation (GDPR) defines consent as freely given, specific, informed and unambiguous, shown by a statement or a clear affirmative action (European Union, 2016).

> **Note:** The next two points describe laws as they read on 2026-12-22. They are not legal advice, and they leave out many conditions and exceptions. Check the current text, and ask a qualified person when real people are involved.

- **GDPR:** consent is one of several legal grounds for processing personal data. Data must be limited to what the purpose needs ("data minimisation"). A person may withdraw consent at any time, and withdrawing must be as easy as giving it (European Union, 2016).
- **Korea, Personal Information Protection Act (PIPA), version in force from 2026-09-11:** consent is one of the grounds for collecting. When asking for it, you must tell the person the purpose, the items collected, how long they are kept and used, and that they may refuse, with any disadvantage of refusing. You may collect only the minimum needed. For a child under 14, the consent of a legal representative is needed. A person may withdraw consent (Republic of Korea, 2026a).

Fuller treatment is in 04-08 and 16-08.

### Licenses

A **license** is the permission a rights holder gives, together with its conditions. In Korea, copyright arises when a work is created, without any registration or notice (Republic of Korea, 2026b). So a missing notice is **not** permission.

Creative Commons Attribution 4.0 International (CC BY 4.0) lets you copy, share and adapt the material, including for commercial use. When you share it you must, among other things, credit the creator, link to the license and say whether you changed it (Creative Commons, n.d.-a). The variant CC BY-NC 4.0 allows only noncommercial use (Creative Commons, n.d.-b).

A license does not settle everything. CC BY 4.0 does not license privacy or publicity rights (Creative Commons, n.d.-a). A photograph under a license may still show a person whose data you have no right to process.

Record the license **when you download**, because pages change. Write down:

| Item | Example of an entry |
|---|---|
| Name and version | CC BY 4.0 |
| Where you read it | the address of the dataset's own page |
| Date you read it | 2026-12-22 |
| What you must do | credit the creator, link the license, mark changes |
| What you may not do | (for a noncommercial license) commercial use |

Also record how the data was gathered: how each item was obtained, how it was sampled, whether people consented and whether they can take consent back. A published list of documentation questions for datasets asks exactly these (Gebru et al., 2021). Full documentation practice is covered in 04-06.

## Step by step

A made-up library has 40 members. 30 live in the city and borrow 5 books a month on average. 10 live in a village and borrow 2 on average. You want the average over all members.

1. **Population:** the 40 members. The true average is $(30 \times 5 + 10 \times 2) / 40 = 4.25$.
2. **Convenience sample:** suppose the first 8 members at the desk are all from the city. Their average is about 5, and nothing in the 8 records tells you that the village is missing.
3. **Stratified sample:** the city is three quarters of the population, so take 6 of your 8 from the city and 2 from the village. If the groups' sample averages were exactly 5 and 2, the estimate would be $(6 \times 5 + 2 \times 2) / 8 = 4.25$.

A random sample will rarely give exactly 4.25. Chance decides who is picked. The next section shows how much.

## Implementation from first principles

### Build the population

Save this as `sampling.py`. It builds the 40 members by rule, so it gives the same data every time.

```python
population = []
for number in range(1, 41):
    if number <= 30:
        group = "city"
        books = 4 + number % 3  # 4, 5 or 6 books a month
    else:
        group = "village"
        books = 1 + number % 3  # 1, 2 or 3 books a month
    population.append({"id": number, "group": group, "books": books})


def mean_books(rows):
    total = 0
    for row in rows:
        total = total + row["books"]
    return total / len(rows)


city = [row for row in population if row["group"] == "city"]
village = [row for row in population if row["group"] == "village"]
print(len(city), mean_books(city))
print(len(village), mean_books(village))
print(len(population), mean_books(population))
print("first 8:", mean_books(population[:8]))
```

**Expected output**

```text
30 5.0
10 2.0
40 4.25
first 8: 5.125
```

The first 8 members are all from the city, so their average is too high.

### Draw by chance

Add this to the end of `sampling.py`. It gives every member a random ticket number and takes the smallest ones, like a raffle.

<!-- ci: continues -->
```python
import random


def draw(rows, k, rng):
    tickets = []
    for row in rows:
        tickets.append((rng.random(), row["id"], row))
    tickets.sort()  # tuples are ordered by their first item
    return [row for ticket, number, row in tickets[:k]]


rng = random.Random(1)  # a fixed seed gives the same draw every run
simple = draw(population, 8, rng)
stratified = draw(city, 6, rng) + draw(village, 2, rng)

for name, sample in [("simple", simple), ("stratified", stratified)]:
    village_count = len([row for row in sample if row["group"] == "village"])
    print(name, village_count, mean_books(sample))
```

**Expected output**

```text
simple 1 4.375
stratified 2 4.125
```

`random.Random(1)` is a random number generator with a fixed **seed**. Python promises that `random()` repeats the same sequence for the same seed (Python Software Foundation, n.d.).

One draw proves little. Repeat both methods 1000 times with different seeds and look at the range of answers.

<!-- ci: continues -->
```python
for name in ["simple", "stratified"]:
    estimates = []
    for seed in range(1000):
        rng = random.Random(seed)
        if name == "simple":
            sample = draw(population, 8, rng)
        else:
            sample = draw(city, 6, rng) + draw(village, 2, rng)
        estimates.append(mean_books(sample))
    average = sum(estimates) / len(estimates)
    print(name, min(estimates), max(estimates), f"{average:.3f}")
```

**Expected output**

```text
simple 2.75 5.625 4.271
stratified 3.5 5.0 4.262
```

Both methods are centred near the true 4.25. The stratified estimates stay in a narrower range, because every sample contains exactly 2 village members and the two groups differ a lot. This is what happened for this population; stratifying helps when the groups differ in the quantity you measure.

### Keep only what consent covers

Each record below carries the purposes the person agreed to. Save this as `consent.py`.

```python
responses = [
    {"id": "p01", "purposes": ["survey", "model"], "withdrawn": False,
     "books": 5, "birth_month": 3},
    {"id": "p02", "purposes": ["survey"], "withdrawn": False,
     "books": 2, "birth_month": 8},
    {"id": "p03", "purposes": ["survey", "model"], "withdrawn": True,
     "books": 6, "birth_month": 1},
    {"id": "p04", "purposes": [], "withdrawn": False,
     "books": 4, "birth_month": 11},
    {"id": "p05", "purposes": ["survey", "model"], "withdrawn": False,
     "books": 1, "birth_month": 6},
]

NEEDED = ["id", "books"]  # birth_month is not needed, so it is dropped


def usable(rows, purpose):
    kept = []
    for row in rows:
        if purpose in row["purposes"] and not row["withdrawn"]:
            kept.append({name: row[name] for name in NEEDED})
    return kept


for purpose in ["survey", "model"]:
    print(purpose, usable(responses, purpose))
```

**Expected output**

```text
survey [{'id': 'p01', 'books': 5}, {'id': 'p02', 'books': 2}, {'id': 'p05', 'books': 1}]
model [{'id': 'p01', 'books': 5}, {'id': 'p05', 'books': 1}]
```

`p02` agreed to the survey only, so the record is left out of model training. `p03` withdrew, and `p04` agreed to nothing. Dropping `birth_month` is data minimisation: a field you never keep cannot leak. Better still, do not ask for it.

An ID such as `p01` is a **pseudonym**. It lets you find a person's records again when they withdraw. If any list links it back to the person, the data is still personal data.

### Write the source record

Save this as `record.py`. It refuses to treat a dataset as documented until the basic facts are filled in.

```python
REQUIRED = ["source", "collected", "method", "consent", "license"]


def missing_fields(entry):
    return [name for name in REQUIRED if not entry.get(name)]


ours = {
    "source": "made-up library survey",
    "collected": "2026-12-22",
    "method": "stratified random sample by where members live",
    "consent": "survey and model training",
    "license": "not shared with others",
}
copied = {"source": "a web page", "collected": "2026-12-22"}

print(missing_fields(ours))
print(missing_fields(copied))
```

**Expected output**

```text
[]
['method', 'consent', 'license']
```

`entry.get(name)` returns `None` when the key is absent, so both an absent and an empty value are reported.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| Results look good in your sample and fail for some group | The frame left that group out | Compare the frame with the population before collecting |
| "We collected a lot, so it is representative" | A larger sample does not repair a biased frame | Change how you choose, not only how many |
| "It was on a public web page, so we may use it" | Visibility was taken for permission | Check the rights holder, the terms, and the law |
| Data cannot be removed when someone withdraws | No ID links records to their consent | Keep a pseudonymous ID and the consent with each record |
| A year later nobody knows the license | It was not written down at download time | Record name, version, address and date then |

## Summary

- The population, the sampling frame and the sample are three different things; a person outside the frame cannot be chosen.
- Random and stratified samples limit what chance does; they do not repair a bad frame.
- Consent is tied to a purpose and can be withdrawn. Collect only what the purpose needs.
- Publicly visible does not mean free to use. A license has conditions and does not settle privacy.
- Write down source, method, consent and license when you collect, not later.

## Exercises

1. ★ A school wants to know how long its pupils sleep. A teacher hands a form to the pupils in the morning study hall, which is optional. Name the population, the sampling frame and the sample. Who is likely to be missing?
2. ★★ A population is 60% group A and 40% group B. You collect 20 records in proportion. How many come from each? Group A's sample average is 7 and group B's is 4. What is the estimate for the whole population?
3. ★★ Using `responses` and `usable` from `consent.py`, print the IDs that may be used for `"model"` if `p05` now withdraws.
4. ★★ You want to publish a cleaned version of a dataset released under CC BY 4.0. List what you must include.
5. ★★★ In `sampling.py`, suppose the frame holds only the city members. Draw samples of size 8 and 30 from the city with seed 0 and print their averages. What does the result show?

## Solutions

<details markdown="1">
<summary>Solution 1</summary>

The population is all pupils of the school. The frame is the pupils who attend the study hall. The sample is those who return the form. Pupils who skip the hall, for example because they arrive late or sleep longer, are missing, and their sleep is likely to differ.

</details>

<details markdown="1">
<summary>Solution 2</summary>

12 from A and 8 from B. The estimate is $\displaystyle (12 \times 7 + 8 \times 4) / 20 = 5.8$, which is the same as 0.6 × 7 + 0.4 × 4.

</details>

<details markdown="1">
<summary>Solution 3</summary>

```python
responses = [
    {"id": "p01", "purposes": ["survey", "model"], "withdrawn": False},
    {"id": "p02", "purposes": ["survey"], "withdrawn": False},
    {"id": "p03", "purposes": ["survey", "model"], "withdrawn": True},
    {"id": "p04", "purposes": [], "withdrawn": False},
    {"id": "p05", "purposes": ["survey", "model"], "withdrawn": False},
]

for row in responses:
    if row["id"] == "p05":
        row["withdrawn"] = True

ids = []
for row in responses:
    if "model" in row["purposes"] and not row["withdrawn"]:
        ids.append(row["id"])
print(ids)
```

**Expected output**

```text
['p01']
```

Removing the record from the next dataset is only part of the work. Copies, and models already trained on it, need their own plan.

</details>

<details markdown="1">
<summary>Solution 4</summary>

Credit the creator and any others named for attribution, keep the copyright, license and warranty-disclaimer notices that were supplied, link to the material where practical, say that you changed it, and state that the original is under CC BY 4.0 with a link to the license (Creative Commons, n.d.-a). Also check separately whether the data contains personal data.

</details>

<details markdown="1">
<summary>Solution 5</summary>

```python
import random

city = [4 + number % 3 for number in range(1, 31)]  # books of the city members

for size in [8, 30]:
    rng = random.Random(0)
    tickets = sorted((rng.random(), index) for index in range(len(city)))
    chosen = [city[index] for ticket, index in tickets[:size]]
    print(size, sum(chosen) / size)
```

**Expected output**

```text
8 4.875
30 5.0
```

With all 30 city members the average is exactly 5.0, and still far from 4.25. A larger sample from the wrong frame gives a more precise answer to the wrong question.

</details>

## References

- Creative Commons. (n.d.-a). *Attribution 4.0 International: Legal code*. https://creativecommons.org/licenses/by/4.0/legalcode.en (accessed 2026-12-22; [archived](http://web.archive.org/web/20261220050223/https://creativecommons.org/licenses/by/4.0/legalcode.en))
  - Supports: permission to share and adapt (Section 2(a)(1)), attribution conditions (Section 3(a)), privacy and publicity rights not licensed (Section 2(b)(1)).
- Creative Commons. (n.d.-b). *Attribution-NonCommercial 4.0 International: Legal code*. https://creativecommons.org/licenses/by-nc/4.0/legalcode.en (accessed 2026-12-22; [archived](http://web.archive.org/web/20261220043827/https://creativecommons.org/licenses/by-nc/4.0/legalcode.en))
  - Supports: rights granted for noncommercial purposes only (Section 2(a)(1)).
- European Union. (2016). *Regulation (EU) 2016/679 (General Data Protection Regulation)*. Official Journal of the European Union, L 119. https://eur-lex.europa.eu/eli/reg/2016/679/oj
  - Supports: definitions of personal data and consent (Article 4(1) and 4(11)), data minimisation (Article 5(1)(c)), legal grounds (Article 6(1)), withdrawal (Article 7(3)).
- Gebru, T., Morgenstern, J., Vecchione, B., Wortman Vaughan, J., Wallach, H., Daumé III, H., & Crawford, K. (2021). Datasheets for datasets. *Communications of the ACM, 64*(12), 86–92. https://doi.org/10.1145/3458723 · arXiv:1803.09010v8. https://arxiv.org/abs/1803.09010v8
  - Supports: questions about how data was acquired, sampled, consented to and how consent can be revoked (arXiv version, Section 3.3).
- Illowsky, B., & Dean, S. (2023). *Introductory statistics 2e*. OpenStax. Section 1.2. https://openstax.org/books/introductory-statistics-2e/pages/1-2-data-sampling-and-variation-in-data-and-sampling (accessed 2026-12-22; [archived](http://web.archive.org/web/20261126075848/https://openstax.org/books/introductory-statistics-2e/pages/1-2-data-sampling-and-variation-in-data-and-sampling))
  - Supports: why samples are used, simple random, stratified and convenience sampling, sampling bias (Section 1.2).
- Python Software Foundation. (n.d.). *Python 3.14 documentation: random — Generate pseudo-random numbers*. https://docs.python.org/3.14/library/random.html
  - Supports: the same sequence from `random()` for the same seed ("Notes on Reproducibility").
- Republic of Korea. (2026a). *개인정보 보호법* [Personal Information Protection Act] (Act No. 21445, in force 2026-09-11). Korean Law Information Center. https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=283839&efYd=20260911 [ko] (accessed 2026-12-22; [archived](http://web.archive.org/web/20261208235915/https://www.law.go.kr/LSW/lsInfoP.do?efYd=20260911&lsiSeq=283839))
  - Supports: definition of personal information (Article 2(1)), grounds for collection and items to tell the person (Article 15(1)–(2)), minimum collection (Article 16(1)), children under 14 (Article 22-2(1)), withdrawal (Article 37(1)).
- Republic of Korea. (2026b). *저작권법* [Copyright Act] (Act No. 21595, in force 2026-10-29). Korean Law Information Center. https://www.law.go.kr/LSW/lsInfoP.do?lsiSeq=285693&efYd=20261029 [ko] (accessed 2026-12-22; [archived](http://web.archive.org/web/20261215044510/https://www.law.go.kr/%25EB%25B2%2595%25EB%25A0%25B9/%25EC%25A0%2580%25EC%259E%2591%25EA%25B6%258C%25EB%25B2%2595))
  - Supports: copyright arises on creation without any formality (Article 10(2)).

## Related chapters

- [02-02 Python data structures](../02-programming/02-python-data-structures.md)
- [02-07 Files and text encoding](../02-programming/07-files-and-text-encoding.md)
- [04-02 Data cleaning](02-data-cleaning.md)
- 04-05 Bias and representativeness
- 04-06 Documentation and provenance
- 04-08 Privacy and licensing

← 03-11 Optimization · [Part 04](README.md) · [04-02 Data cleaning →](02-data-cleaning.md)
