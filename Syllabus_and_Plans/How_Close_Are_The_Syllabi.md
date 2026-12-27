# How close are the NIT syllabi?

Written on 26 Dec 2026, extended on 27 Dec 2026. It compares the NIT Hamirpur NEP syllabus with 29 other NITs, using the files in `Other_NITs/`. Use it to decide whose papers to trust for a course. For the course codes and semesters at each NIT, open `Find_Your_NIT.md`. For links and years, open `Other_NITs/SOURCES.md`.

**Short answer**

- **Core CSE courses are nearly the same everywhere.** For Operating Systems, DBMS, Theory of Computation, Compiler Design, Algorithms and Networks, any NIT paper is good practice.
- **Closest all-round: NIT Durgapur** (Close in 12 of 16 core CSE courses), then NIT Jalandhar, NIT Srinagar, MNIT Jaipur and MNNIT Allahabad (10 each). Among the institutes whose papers we have in number, NIT Kurukshetra is Close in 9 and NIT Trichy in 8.
- **The NITs added on 27 Dec** (Close, out of the same 16 courses): Andhra Pradesh, Goa 12; Mizoram, Rourkela, Uttarakhand 11; Warangal 10; Patna 9; Jamshedpur, Nagaland, Puducherry, Sikkim 8; MANIT Bhopal 6; Manipur, Raipur 5. VNIT Nagpur and Agartala are left out of this count, because only their first-year syllabus was found.
- **Take care** with OOP (most papers here are in Java; Hamirpur uses C++), Simulation, Optimization, Game Theory, Differential Equations and Engineering Economics: few institutes teach the same topics.

## How to read the tables

- The number is the share of the Hamirpur topics that also appear in that institute's syllabus. For each course, 4 to 18 topics from the Hamirpur syllabus were looked up by keyword.
- **Close** means 75% or more. **Partly** means 50 to 74%. Below 50%, or no such course found, the institute is left out.
- It is a keyword check done by a script, not a careful reading. Treat 80% and 90% as the same.
- "Papers we have" counts the files in the `Papers_Other_NITs/` folders. NIT Rourkela and NIT Patna publish their syllabus as web pages, not as one PDF. They are now in the Close and Partly columns. A course whose text is not on their pages is left out.
- "Silchar (2018)" is the older full syllabus of NIT Silchar. It is used only for courses that the new 2025 file does not explain.

## Which NITs have only a part

A scheme lists course names only. It cannot give a topic match, so those courses have no number here.

| NIT | What we have | What has a number |
|---|---|---|
| VNIT Nagpur | full 2025 scheme, plus the first-year course book | first-year courses, data structures, digital and microprocessor |
| Agartala | first year only (2021) | first-year courses |
| Arunachal Pradesh | nothing opened; the official site was down | none |
| Mizoram | scheme for Sem 3 to 8, topics for the main CSE courses | main CSE courses |
| Manipur | full scheme, topics for CSE courses only | CSE courses; no first-year maths, physics or English |
| MANIT Bhopal | new 2025 scheme, but the topics are from the 2021 syllabus | 2021 topics, and first year from the 2025 book |
| Uttarakhand | full syllabus, but no topics for first-year maths, physics or English | CSE courses |

## Semester 1 and 2

| Course | Close | Partly | Papers we have |
|---|---|---|---|
| MA-111 Linear Algebra and Calculus | Raipur 92, Silchar 92 | Agartala 69, Goa 69, Puducherry 69, Calicut 62, Durgapur 62, Jalandhar 62, Jamshedpur 62, Meghalaya 62, VNIT Nagpur 62, Warangal 62, Patna 54 | Durgapur 4, Kurukshetra 3, Delhi 3, MNIT Jaipur 2, Silchar 2, Patna 2, MANIT Bhopal 1, Arunachal Pradesh 1, Raipur 1, Jalandhar 1 |
| CS-111 C Programming | Andhra Pradesh 100, Delhi 100, Durgapur 100, Goa 100, MANIT Bhopal 100, Meghalaya 100, Patna 100, Uttarakhand 100, Agartala 92, Calicut 92, Jalandhar 92, Jamshedpur 92, MNNIT 92, Rourkela 92, Surathkal 92, VNIT Nagpur 92, Warangal 92, MNIT 83, Mizoram 83, Puducherry 83, SVNIT Surat 83, Sikkim 83, Silchar 83, Kurukshetra 75 | Raipur 67, Manipur 50 | Patna 4, Kurukshetra 3, Delhi 2, Arunachal Pradesh 2, Jalandhar 1, Durgapur 1 |
| CS-121 Python and Data Structures | Puducherry 100, Surathkal 85, Durgapur 77 | Goa 69, Jalandhar 69, Kurukshetra 69, MANIT Bhopal 62, Meghalaya 62, Nagaland 62, Raipur 62, Rourkela 62, SVNIT Surat 62, Sikkim 62, Srinagar 62, Warangal 62, Andhra Pradesh 54, Delhi 54, MNIT 54, MNNIT 54, Manipur 54, Mizoram 54, Patna 54, Uttarakhand 54, VNIT Nagpur 54 | Kurukshetra 6, MNIT Jaipur 2, Arunachal Pradesh 2, Jalandhar 1, Delhi 1 |
| MA-121 Differential Equations | Meghalaya 88, SVNIT Surat 75, Silchar 75 | Durgapur 62, Goa 62, Jalandhar 62, Patna 62, Surathkal 62, Agartala 50, Jamshedpur 50, Rourkela 50, VNIT Nagpur 50 | Durgapur 7, Kurukshetra 2, Arunachal Pradesh 2, MNIT Jaipur 1, Jalandhar 1 |
| PH-101 Engineering Physics | Raipur 82 | Andhra Pradesh 64, Nagaland 64, Puducherry 64, Silchar 64, Agartala 55, Jamshedpur 55, MANIT Bhopal 55, Patna 55, VNIT Nagpur 55 | Durgapur 6, Kurukshetra 4, Patna 2, Arunachal Pradesh 2, MNIT Jaipur 1, MANIT Bhopal 1, Raipur 1, Jalandhar 1 |
| ME-101 Basic Mechanical | - | - | BIT Mesra 4, Arunachal Pradesh 2, Durgapur 2 |
| HS-101 Communication Skills | Jalandhar 100, Patna 100, SVNIT Surat 100, Agartala 92, Raipur 92, Surathkal 92, Meghalaya 83, Sikkim 83, Warangal 83, Durgapur 75, MANIT Bhopal 75, Nagaland 75, Puducherry 75, Silchar 75 | Calicut 67, Andhra Pradesh 58, Jamshedpur 58, VNIT Nagpur 58, Rourkela 50 | Arunachal Pradesh 2, Durgapur 2, Patna 2, MNIT Jaipur 1, Raipur 1 |
| HS-103 Human Values | Meghalaya 83, Rourkela 83 | MANIT Bhopal 67, Delhi 50, Durgapur 50, Goa 50, MNIT 50, MNNIT 50, Puducherry 50, Surathkal 50, Trichy 50 | Patna 1, Delhi 1 |

## Semester 3

| Course | Close | Partly | Papers we have |
|---|---|---|---|
| CS-212 Discrete Structures | Durgapur 100, Surathkal 100, Delhi 90, Rourkela 90, Andhra Pradesh 80, Goa 80, Jalandhar 80, MNNIT 80, Meghalaya 80, Mizoram 80, Trichy 80 | MNIT 70, Manipur 70, Silchar 70, Calicut 60, Jamshedpur 60, Kurukshetra 60, Raipur 60, SVNIT Surat 60, Warangal 60, Srinagar 50 | Rourkela 12, Silchar 10, Kurukshetra 3, Arunachal Pradesh 2, Patna 1, Srinagar 1 |
| CS-213 OOP | Andhra Pradesh 100, Durgapur 100, Goa 100, Kurukshetra 100, Manipur 100, Meghalaya 100, Puducherry 100, Rourkela 100, SVNIT Surat 100, Silchar 100, Srinagar 100, Nagaland 86, Patna 86, Sikkim 86, Uttarakhand 86, Warangal 86 | Calicut 71, Jalandhar 71, MNIT 71, MNNIT 71, Raipur 57, Surathkal 57 | Rourkela 4, Kurukshetra 3, Arunachal Pradesh 2, Patna 2, Srinagar 1 |
| CS-214 Data Structures | Delhi 92, Durgapur 92, Meghalaya 92, Patna 92, Rourkela 92, Silchar 92, Surathkal 92, Uttarakhand 92, Goa 85, MNIT 85, Manipur 85, Puducherry 85, Sikkim 85, Trichy 85, Warangal 85, Andhra Pradesh 77, Calicut 77, Jalandhar 77, Mizoram 77, SVNIT Surat 77, Srinagar 77 | Kurukshetra 69, MANIT Bhopal 69, Nagaland 69, MNNIT 54 | Rourkela 13, Kurukshetra 12, Silchar 10, Arunachal Pradesh 2, Patna 2, Srinagar 1 |
| CS-215 Computer Graphics | Jamshedpur 92, Kurukshetra 92, Mizoram 85, Puducherry 85, Jalandhar 77, Manipur 77, Rourkela 77, Trichy 77 | Sikkim 69, Silchar (2018) 69, Andhra Pradesh 62, Nagaland 62, Raipur 62, Durgapur 54, Meghalaya 54, Srinagar 54 | Rourkela 8, SVNIT Surat 3 |
| EC-219 Digital Electronics | Meghalaya 92, Durgapur 85, Goa 85, Kurukshetra 85, SVNIT Surat 85, Srinagar 85, Trichy 85, Andhra Pradesh 77, Patna 77, Rourkela 77, Sikkim 77, Silchar 77 | Jalandhar 69, Jamshedpur 69, Manipur 69, Raipur 69, Surathkal 69, Uttarakhand 69, VNIT Nagpur 69, Calicut 62, MANIT Bhopal 62, Nagaland 62 | Rourkela 15, Kurukshetra 13, Silchar 8, Arunachal Pradesh 5, Patna 2, Delhi 1, Srinagar 1 |
| MA-219 Probability and Statistics | Andhra Pradesh 93, Calicut 86, Goa 86, Jalandhar 86, SVNIT Surat 86, Trichy 86 | Rourkela 71, Jamshedpur 64, Puducherry 64, Srinagar 64, Surathkal 64, Warangal 64, Kurukshetra 57, Silchar 50, Uttarakhand 50 | Rourkela 14, Silchar 3, Arunachal Pradesh 2, Srinagar 1 |

## Semester 4

| Course | Close | Partly | Papers we have |
|---|---|---|---|
| CS-221 Microprocessor | Jamshedpur 100, MNNIT 100, Silchar 100, Andhra Pradesh 82, Jalandhar 82, Kurukshetra 82, MNIT 82, Nagaland 82 | Patna 73, SVNIT Surat 73, Sikkim 73, Srinagar 73, Uttarakhand 73, Surathkal 55, VNIT Nagpur 55 | Rourkela 11, SVNIT Surat 6, Arunachal Pradesh 1, Durgapur 1 |
| CS-222 Operating Systems | Kurukshetra 100, MNIT 100, Warangal 100, Delhi 93, Goa 93, Jamshedpur 93, Mizoram 93, Sikkim 93, Srinagar 93, Trichy 93, Uttarakhand 93, Jalandhar 87, Meghalaya 87, Patna 87, Rourkela 87, SVNIT Surat 87, Andhra Pradesh 80, Durgapur 80, Puducherry 80, Raipur 80 | Calicut 73, Nagaland 73, Silchar (2018) 73, Manipur 67, Surathkal 67, MANIT Bhopal 60 | Kurukshetra 18, Rourkela 13, Delhi 4, Trichy 3, Arunachal Pradesh 1, Durgapur 1, Patna 1, Raipur 1 |
| CS-223 Computer Organization | Jalandhar 100, Nagaland 94, Goa 88, MANIT Bhopal 88, Mizoram 88, Rourkela 88, Uttarakhand 81, Warangal 81, Calicut 75, Kurukshetra 75, MNIT 75, MNNIT 75, Meghalaya 75, Patna 75, Silchar 75 | Andhra Pradesh 69, Durgapur 69, Srinagar 69, Surathkal 69, Delhi 62, Manipur 62, Raipur 62, Puducherry 56, Trichy 56 | Kurukshetra 15, Rourkela 14, Arunachal Pradesh 2, Delhi 2, Trichy 2, Patna 1 |
| CS-224 Theory of Computation | Rourkela 100, Kurukshetra 93, MNIT 93, Meghalaya 93, Raipur 93, SVNIT Surat 93, Andhra Pradesh 87, Srinagar 87, Trichy 87, Durgapur 80, Goa 80, MNNIT 80, Mizoram 80, Puducherry 80, Silchar (2018) 80, Surathkal 80, Uttarakhand 80, Warangal 80 | Calicut 73, Jalandhar 73, MANIT Bhopal 73, Nagaland 73, Sikkim 73, Manipur 60, Patna 60, Jamshedpur 53 | Rourkela 18, Patna 10, Trichy 4, Arunachal Pradesh 2, Delhi 2, Srinagar 2, Raipur 1 |
| CS-241 Data Communication | MANIT Bhopal 77, Rourkela 77 | MNIT 69, Surathkal 69, Trichy 69, Uttarakhand 69, Kurukshetra 62, Manipur 62, Meghalaya 62, Silchar 62, Durgapur 54 | Rourkela 13, Arunachal Pradesh 2, Delhi 2 |
| CS-242 Optimization | Delhi 83, Goa 83 | Calicut 67, Durgapur 67, Surathkal 58, Andhra Pradesh 50, MNNIT 50 | Rourkela 10, Patna 2, Arunachal Pradesh 1 |
| CS-243 Simulation | Andhra Pradesh 75 | Silchar (2018) 50 | - |

## Semester 5

| Course | Close | Partly | Papers we have |
|---|---|---|---|
| CS-311 Algorithms | Delhi 92, Durgapur 92, Jalandhar 92, Jamshedpur 92, Patna 92, SVNIT Surat 92, Goa 85, MNIT 85, MNNIT 85, Mizoram 85, Raipur 85, Rourkela 85, Srinagar 85, Uttarakhand 85, Andhra Pradesh 77, Kurukshetra 77, MANIT Bhopal 77, Manipur 77, Puducherry 77, Sikkim 77 | Meghalaya 69, Silchar 69, Trichy 69, Surathkal 62, Warangal 62, Calicut 54 | Kurukshetra 9, Trichy 7, Patna 5, SVNIT Surat 1 |
| CS-312 Compiler Design | Delhi 92, Jalandhar 92, Jamshedpur 92, MNNIT 92, Meghalaya 92, Mizoram 92, Srinagar 92, MNIT 85, Trichy 85, Uttarakhand 85, Andhra Pradesh 77, Goa 77, Kurukshetra 77, Nagaland 77, Patna 77, Raipur 77, Rourkela 77, Sikkim 77, Silchar (2018) 77 | Durgapur 69, MANIT Bhopal 69, Manipur 69, Puducherry 69, SVNIT Surat 69, Warangal 69, Calicut 62, Surathkal 62 | Trichy 7, Patna 3 |
| CS-313 Computer Networks | Durgapur 100, Jamshedpur 100, Andhra Pradesh 92, Sikkim 92, Trichy 92, Goa 83, Jalandhar 83, Kurukshetra 83, Manipur 83, Mizoram 83, Patna 83, MANIT Bhopal 75, MNNIT 75, Srinagar 75, Warangal 75 | Calicut 67, Nagaland 67, Puducherry 67, Raipur 67, SVNIT Surat 67, Silchar (2018) 67, Surathkal 67, Uttarakhand 67, MNIT 58, Rourkela 58, Meghalaya 50 | Patna 8, Kurukshetra 7, Trichy 6 |
| CS-314 Artificial Intelligence | Jamshedpur 100, Calicut 91, Mizoram 91, Silchar 91, Andhra Pradesh 82, Delhi 82, MNIT 82, Manipur 82, Meghalaya 82, Puducherry 82, Raipur 82, Surathkal 82, Uttarakhand 82 | MNNIT 73, SVNIT Surat 73, Srinagar 73, Trichy 73, Durgapur 64, Jalandhar 64, Patna 64, Sikkim 64, Warangal 64, Goa 55, MANIT Bhopal 55 | Silchar 8, Patna 7, Trichy 1 |
| CS-352 Graph Theory | Jamshedpur 100, Silchar (2018) 100, Surathkal 100, Goa 92, Srinagar 92, MNNIT 83, Puducherry 83, Trichy 83, Durgapur 75, Kurukshetra 75 | MNIT 67, Rourkela 67, Calicut 50 | BIT Mesra 1 |
| CS-353 Information Retrieval | Andhra Pradesh 83, MNIT 75 | Durgapur 67, Rourkela 67, Uttarakhand 67, Surathkal 50 | BIT Mesra 3 |

## Semester 6

| Course | Close | Partly | Papers we have |
|---|---|---|---|
| CS-321 Image Processing | Delhi 100, Trichy 100, Calicut 86, MNIT 86, Patna 86, Silchar (2018) 86, MANIT Bhopal 79, Manipur 79, Srinagar 79, Uttarakhand 79 | Jalandhar 71, SVNIT Surat 71, Sikkim 71, MNNIT 64, Warangal 64, Kurukshetra 57, Durgapur 50, Surathkal 50 | Trichy 6, Arunachal Pradesh 1, Durgapur 1 |
| CS-322 DBMS | Trichy 100, Durgapur 93, Goa 93, Uttarakhand 93, Andhra Pradesh 87, Jalandhar 87, Jamshedpur 87, MNIT 87, Mizoram 87, Nagaland 87, SVNIT Surat 87, Srinagar 87, Calicut 80, Delhi 80, MANIT Bhopal 80, Rourkela 80, Warangal 80 | Kurukshetra 73, Meghalaya 73, Raipur 73, MNNIT 67, Patna 67, Puducherry 67, Surathkal 67, Sikkim 60, Silchar 60, Manipur 53 | Kurukshetra 17, Trichy 5, Arunachal Pradesh 4, Patna 3, Durgapur 2 |
| CS-323 Software Engineering | Nagaland 93, Patna 93, Puducherry 93, Sikkim 93, Durgapur 86, Rourkela 86, Trichy 86, MANIT Bhopal 79, Mizoram 79, Srinagar 79, Uttarakhand 79, Warangal 79 | Andhra Pradesh 71, Calicut 71, Jamshedpur 71, Kurukshetra 71, Manipur 71, Meghalaya 71, Silchar (2018) 71, Delhi 64, Goa 64, Jalandhar 64, Surathkal 64, MNNIT 57, MNIT 50, SVNIT Surat 50 | Kurukshetra 8, Trichy 5, Patna 4, Arunachal Pradesh 2, Durgapur 1 |
| CS-341 Game Theory | Durgapur 88, Warangal 88, Andhra Pradesh 75, Surathkal 75 | Patna 62, Trichy 62, Calicut 50 | Durgapur 1 |
| CS-343 NLP | SVNIT Surat 100, Surathkal 93, MNIT 86, Meghalaya 86, Kurukshetra 79, Silchar (2018) 79 | Jalandhar 71, Patna 71, Trichy 71, Calicut 64, MANIT Bhopal 64, Durgapur 57, Srinagar 57 | Trichy 5, SVNIT Surat 2, Arunachal Pradesh 1 |
| CS-361 Cloud Computing | Goa 100, Puducherry 83, Trichy 83, Jalandhar 75, Silchar (2018) 75, Uttarakhand 75 | Calicut 67, Kurukshetra 67, Nagaland 67, Patna 67, Srinagar 67, Durgapur 58, Surathkal 58, Andhra Pradesh 50, MNIT 50, Warangal 50 | Trichy 3 |
| CS-363 Neural Network | Meghalaya 85, Durgapur 77, SVNIT Surat 77 | Calicut 69, Srinagar 69, Delhi 62, MNIT 62, Surathkal 54 | Silchar 5, Trichy 3, Arunachal Pradesh 2 |
| CS-381 Distributed Systems | Goa 92, Nagaland 92, SVNIT Surat 92, MNIT 83, Surathkal 83, Durgapur 75, Jalandhar 75, Kurukshetra 75, MNNIT 75 | MANIT Bhopal 67, Rourkela 67, Warangal 67, Meghalaya 58, Patna 58, Silchar (2018) 58, Srinagar 58, Trichy 58, Andhra Pradesh 50, Calicut 50 | SVNIT Surat 5, Silchar 4 |
| CS-382 Machine Learning | Puducherry 93, Calicut 87, MNIT 87, Trichy 87, Durgapur 80, MNNIT 80, Meghalaya 80, Mizoram 80, Patna 80 | Delhi 73, Jalandhar 73, MANIT Bhopal 73, SVNIT Surat 73, Srinagar 73, Surathkal 73, Uttarakhand 73, Warangal 73, Manipur 67, Andhra Pradesh 60, Goa 60, Sikkim 60 | Trichy 7, Kurukshetra 5, Patna 5, Silchar 5, Arunachal Pradesh 2, Durgapur 2, SVNIT Surat 1 |
| HS-321 Engineering Economics | Nagaland 80 | Surathkal 70, MANIT Bhopal 60, Silchar 60, Jalandhar 50 | Trichy 3, MNIT Jaipur 2 |

## Semester 7

| Course | Close | Partly | Papers we have |
|---|---|---|---|
| CS-411 Computer Architecture | Goa 91, Jamshedpur 91, MNNIT 91, Calicut 82, Durgapur 82, Meghalaya 82 | Jalandhar 73, Trichy 73, Warangal 73, MANIT Bhopal 55, MNIT 55, Raipur 55, SVNIT Surat 55 | IIT Patna 5, Trichy 4 |
| CS-412 Information Security | Jalandhar 100, Durgapur 89, MNNIT 89, Srinagar 89, Surathkal 89, Andhra Pradesh 83, Nagaland 83, Puducherry 83, Rourkela 83, Sikkim 83, Uttarakhand 83, Warangal 83 | Goa 72, MNIT 72, Raipur 72, Silchar (2018) 72, Trichy 72, Kurukshetra 67, MANIT Bhopal 67, Meghalaya 67, Patna 56, SVNIT Surat 56 | Trichy 7, Patna 6, Silchar 5 |
| CS-413 Data Warehousing and Mining | Durgapur 100, Nagaland 100, Kurukshetra 91, MANIT Bhopal 91, MNNIT 91, Surathkal 91, Calicut 82, Goa 82, MNIT 82, Patna 82, Warangal 82 | Raipur 73, Jalandhar 64, Sikkim 64, Silchar (2018) 64, Srinagar 64 | Patna 3, Trichy 3 |
| CS-431 Information Theory | Silchar (2018) 100, MANIT Bhopal 88, Patna 88 | Goa 50 | BIT Mesra 2 |
| CS-432 Soft Computing | Delhi 100, Durgapur 89, Goa 89, Jalandhar 89, Kurukshetra 89, Surathkal 89, Andhra Pradesh 78, Jamshedpur 78, MNNIT 78, Meghalaya 78, Patna 78, Puducherry 78, SVNIT Surat 78, Trichy 78 | - | Kurukshetra 3 |
| CS-433 Big Data | Andhra Pradesh 100, Jalandhar 100, Kurukshetra 100, MNNIT 100, Patna 100, SVNIT Surat 100, Silchar (2018) 100, Srinagar 100, Durgapur 83, MNIT 83, Puducherry 83, Surathkal 83 | Trichy 67, Goa 50, MANIT Bhopal 50 | IIT Patna 2, BIT Mesra 1 |
| CS-452 Deep Learning | Calicut 100, Delhi 100, Goa 100, Meghalaya 100, Srinagar 100, Warangal 100, Durgapur 88, SVNIT Surat 88, Surathkal 88, MNIT 75, Patna 75, Sikkim 75 | Andhra Pradesh 62, MNNIT 62, Puducherry 62, Trichy 62, Rourkela 50 | IIT Patna 5, Trichy 1 |
| CS-471 Internet of Things | Goa 100, MNIT 100, Trichy 100, Uttarakhand 100, Andhra Pradesh 86, Meghalaya 86, Patna 86, Puducherry 86, Warangal 86 | Durgapur 71, Jalandhar 71, MNNIT 71, Srinagar 71, Surathkal 71, Calicut 57, SVNIT Surat 57 | Patna 5, BIT Mesra 2 |

## Semester 8

| Course | Close | Partly | Papers we have |
|---|---|---|---|
| CS-461 Reinforcement Learning | Patna 100, Surathkal 100, Andhra Pradesh 83, Delhi 83 | Jalandhar 67, Meghalaya 67, Puducherry 67, SVNIT Surat 50 | BIT Mesra 2 |
| CS-462 Cyber Security | Durgapur 100, Goa 100, Kurukshetra 100, MNIT 100, SVNIT Surat 100, Srinagar 100, Surathkal 100, Uttarakhand 100, Warangal 100, Andhra Pradesh 75, Calicut 75, Jalandhar 75, MANIT Bhopal 75, MNNIT 75, Meghalaya 75, Patna 75, Trichy 75 | - | BIT Mesra 1 |
| CS-481 Blockchain | Andhra Pradesh 100, Durgapur 100, Goa 100, Warangal 100, MNIT 89, MNNIT 89, Puducherry 89, Meghalaya 78, SVNIT Surat 78 | Jalandhar 67, Trichy 67, Surathkal 56 | Patna 2, BIT Mesra 1, IIT Patna 1 |
| CS-483 Parallel Computing | Jamshedpur 100, Andhra Pradesh 86, MNIT 86, MNNIT 86, Silchar (2018) 86, Trichy 86 | Durgapur 71, Goa 71, SVNIT Surat 71, Uttarakhand 71, Warangal 71, Calicut 57, Jalandhar 57, Sikkim 57, Surathkal 57 | BIT Mesra 2 |

## Not compared

| Course | Why |
|---|---|
| CS-351, CS-362, CS-342 | no papers to compare, or the topics are too mixed for a keyword check |
| CS-451, CS-464, CS-472 | too few matching courses elsewhere |
| CS-463, CS-482, CS-484 | no public papers |

## Things to watch

- The new NIT Silchar file (2025) explains only years 1 and 2. Years 3 and 4 come from its 2018 syllabus.
- The old numbers were kept. One of them is weak: Meghalaya 82 in CS-411 comes from its basic Computer Organization course, because it has no separate advanced course.
- The numbers for Kurukshetra are from its older files. A full 2025 syllabus was added on 27 Dec. `Find_Your_NIT.md` uses that one. The file named "2023 Scheme All Semesters" holds only the first-year scheme.
- The new numbers were checked more strictly: the matching text had to sit inside the right course. So a new number can be a little lower than an old one for the same quality of match.
- NIT Nagaland's file follows its 2012 rules, and NIT Jamshedpur's file prints no year. Check with someone there before you trust them.
- Scanned files (Raipur Sem 3 and 4, Silchar 2018) were read by OCR, so a topic can be missed.
- Some syllabi are from another year than the papers. Check the topic tables in each semester's index as well.
- The AICTE model syllabus is also in the folder. It was not scored, because no papers come from it.
