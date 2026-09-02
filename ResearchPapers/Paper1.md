```python
import os
print(os.listdir('.'))
for root, dirs, files in os.walk('.'):
    for f in files:
        if 'Amusat' in f or f.endswith('.pdf'):
            print(os.path.join(root, f))


```

```text
['Amusat322019AJRCOS47983.pdf']
./Amusat322019AJRCOS47983.pdf


```

```python
import pypdf

reader = pypdf.PdfReader('Amusat322019AJRCOS47983.pdf')
print(f"Total pages: {len(reader.pages)}")
for i, page in enumerate(reader.pages):
    print(f"--- PAGE {i+1} ---")
    print(page.extract_text())


```

```text
Total pages: 8
--- PAGE 1 ---
_____________________________________________________________________________________________________
 
 
*Corresponding author: E
-
mail: 
oalade75@lautech.edu.ng, 
aoamusat@student.lautech.edu.ng,
 
otadedeji@lautech.edu.ng
;
 
 
 
 
Asian Journal of Research in Computer Science
 
 
3
(
2
): 
1
-
8
, 20
19
; Article no.AJRCOS
.47983
 
ISSN: 2581
-
8260
 
 
 
 
 
Solving Nurse Scheduling Problem Using Constraint 
Programming (CP) Technique
 
 
Oluwaseun M. Alade
1
, Akeem O. Amusat
1
*
 
and Oluyinka T. Adedeji
1
 
 
1
Department of Computer Science and Engineering, Faculty of Engineering and Technology, Ladoke 
Akintola University of Technology, Ogbomoso, Nigeria.
 
 
Authors’ contributions
 
 
 
This work was carried out in collaborat
ion 
among
 
all Authors. 
Author OMA 
formulated
 
the constraint 
programming 
algorithm
 
for so
lving nurse scheduling problem 
and wrote the first draft of the 
manuscript. 
Author AOA 
implement
ed
 
the 
formulated algorithm
 
using Python programming language. 
Author OTA 
managed the literature searches,
 
references and does
 
the final manuscript. All authors 
read and approved the final manuscript.
 
 
Article Information
 
 
DOI:
 
10.9734/AJRCOS/2019
/
v3i2
3008
8
 
Editor(s):
 
(1)
 
Prof.  M. A. Jayaram, Director, Department of Master of Computer Applications, Siddaganga
 
Institute of Technology, 
Tumakuru, India
.
 
(2)
 
Dr. Hasibun Naher, Associate Professor, Department of Mathematics and Natural Sciences,  BRAC University, Dhaka, 
Bangladesh
.
 
Reviewers:
 
(1) 
Anthony Spiteri Staines, University of Malta, Malta
.
 
(2)
 
Pasupuleti 
Venkata Siva Kumar, Vallurupalli Nageswara Rao Vignana Jyothi Institute of Engineering &Technology, India
.
 
(3)
 
Mudasir M. Kirmani, Sher
-
e
-
Kashmri Unviersity of Agricultural Sciences and Technology of Kashmir, India
.
 
Complete Peer review History:
 
http://www
.sdiarticle3.com/review
-
history/47983
 
 
 
 
Received 
13 January
 
20
19
 
 
Accepted 
24
 
Mar
ch 20
19
 
Published 
12 April 2019
 
 
 
ABSTRACT
 
 
Staff scheduling is a universal problem that can be encountered in many organizations, such as call 
centers, educational institution, industry, hospital, and any other public services. It is one of the 
most important aspects of workforce management strateg
y. Mostly, it is prone to errors or issues as 
there are many entities that should be addressed, such as the staff turnover, employee availability, 
time between rotations, unusual periods of activity, and even the last
-
minute shift changes. In this 
paper, c
onstraint programming (CP) algorithm was developed to solve the nurse scheduling 
problem. The developed constraint programming algorithm was then implemented using python 
programming language. The developed CP algorithm was experimented with varying number
 
of 
nurses. Experimental result confirmed that CP algorithm was able to solve nurse scheduling 
problem with promising results.
 
 
Original Research 
Article
 
--- PAGE 2 ---
 
 
 
 
Alade
 
et al.
;
 
AJRCOS
, 
3
(
2
): 
1
-
8
, 20
19
; Article no.
AJRCOS
.
47983
 
 
 
 
2
 
 
Keywords: 
Constraint satisfaction problem; constraint programming; nurse scheduling problem.
 
 
1. 
INTRODUCTION
 
 
Nurse scheduling is nothing but a weekly or 
monthly plan for all nurses in hospital, and is 
obtained by assigning shift categories to the 
nurses or assigning nurses 
to shift. Nurse 
Scheduling represents a task which consists of 
creating a schedule for the nurses in a hospital. 
The Nurse Scheduling Problem (NSP) is a 
common problem every hospital faces every day.
 
 
Constraint Programming (CP) is a relatively 
modern tech
nology for solving constraint 
satisfaction and constraint optimization problems. 
It has arisen as a combination of techniques 
mainly coming from the operational research 
domain, artificial intelligence, and programming 
languages. The last 20 years CP has b
een 
successfully applied in different application 
areas, for instance to express geometric 
coherence in computer graphics, for the 
conception of complex mechanical structures, to 
ensure and/or restore data consistency, to locate 
faults in electrical engine
ering, and even for DNA 
sequencing in molecular biology 
[1]
. 
 
 
2. 
LITERATURE REVIEW
 
 
Literature on nurse rostering and scheduling is 
very extensive. One may refer to literature 
reviews on the subject that provide in
-
depth 
studies on this problem such as 
[2
,
3
]
. A wide 
variety of methods have been used to tackle 
nurse scheduling which includes: mathematical 
programming 
[4
]
, constraint programming 
[5
]
, 
heuristics and meta
-
heuristics, hybrid methods 
as well as simulation. Even creative methods 
such as auction systems have been applied to 
tackle nurses’ preferences 
[6
]
.
 
 
Abernathy
 
et a
l
.
[7
]
 
isolated nurse scheduling 
from the general staffing problem and 
solved it 
using mathematical (stochastic) programming 
techniques. 
[8
]
 
propose a two
-
phase goal 
programming heuristic for the nurse scheduling 
problem. 
[9
]
 
describe a software system called 
“Horoplan” for scheduling nurses in a large 
hospital. Apart from ro
stering, the system also 
covers some short
-
term staffing decisions. 
 
 
Burke
 
et al.
[
10
]
 
hybridize a tabu search approach 
with algorithms that are based upon human
-
inspired improvement techniques. 
[11
]
 
present
 
a 
mixed
-
integer quadratic programming formulation 
to calculate the number of nurses from a certain 
skill category to do a number of shifts per day. 
Three non
-
overlapping shift types of 8 hours 
each are used. The goal function aims at 
minimizing the differ
ence between a given lower 
limit for the number of nurses and the variables, 
which are the number of nurses.
 
 
Rosenbloom
  
and 
Goertzen
 
[12
]
 
developed an 
integer programming algorithm for cyclical 
scheduling. The approach consists of 3 stages. A 
set of poss
ible schedules is generated in the first 
stage. The resulting schedules are evaluated 
with respect to work regulations and work 
patterns. In the second stage, the minimum daily 
coverage constraints are solved with an integer 
program. The third stage conver
ts the solution 
into work patterns for each nurse. Even though 
optimal solutions are generated, the approach 
only considers work stretches and days off.
 
 
Jaumard et al.
[13
]
 
propose an exact solution 
approach for a flexible realistic model of the 
nurse sche
duling problem. The generalized 
linear programming model applies column 
generation and branch and bound. It allows full 
exploration of the set of feasible solutions. The 
authors claim that their model is more flexible to 
address changes in the scheduling e
nvironment 
than a heuristic model is. However, in practice, 
the conflicting nature of the nurse scheduling 
constraints makes it very difficult to find feasible 
solutions.
 
 
Cheng  and Wu 
[14
]
 
developed a nurse rostering 
system for solving one particular hos
pital 
problem. They make use of the ILOG solver for 
generating a schedule that satisfies a large set of 
rules (such as preferred consecutive patterns 
and shift balance among nurses). The rules are 
divided into hard and soft constraints. Solutions 
are gener
ated with a 4
-
step procedure,
 
that is 
specifically oriented towards solving the 
particular problem. This contribution is less 
generic because of the problem specific 
modelling
 
but nonetheless, it has been applied in 
a real modern hospital and as such is a 
significant relatively recent addition to the 
literature.
 
 
Smith and Wiggins 
[1
5
]
 
presents an interactive 
algorithm which helps the scheduler to construct 
a cyclical schedule.
 
The algorithm takes 
coverage constraints and days off policies into 
account and it determines the number of 
personnel members, which is a staffing decision. 
Not all the staff members can have rotating 
schedules, however. In view of more recent 
--- PAGE 3 ---
 
 
 
 
Alade
 
et al.
;
 
AJRCOS
, 
3
(
2
): 
1
-
8
, 20
19
; Article no.
AJRCOS
.
47983
 
 
 
 
3
 
 
development
s in nurse rostering, this early 
heuristic for cyclical schedules cannot really be 
considered for practical use today.
 
 
Berrada et al.
[1
6
]
 
combine
d
 
tabu search with a 
multi
-
objective approach (see also goal 
programming in the above sections). It is 
interes
ting that a meta
-
heuristic is applied 
instead of an optimization approach but we think 
that the problem is of relatively low relevance to 
the real
-
world situation because it looks only at 
switching days off and working days for different 
people.
 
 
Dowsland 
 
and Aickelin 
[17
]
 
makes use of 
different neighborhood search strategies in a 
tabu search algorithm. The heuristic oscillates 
between feasible solutions meeting the 
personnel requirements and schedules 
concentrating on the nurses’ preferences. At any 
time 
of the planning period, the algorithm must 
provide enough personnel with the requested 
qualities, while satisfying the people by granting 
personal requests in a fair manner. The 
attractiveness of work patterns differs from 
person to person. Rather than des
igning a 
generic, widely applicable algorithm, the model 
was developed for solving the personnel 
scheduling problem in one particular hospital and 
produces very good quality results for that data.
 
 
Tanomaru 
[18
]
 
presents a genetic algorithm to 
solve a staf
f scheduling problem. The objective is 
to minimize the total wage cost in a situation 
where the number of personnel is not fixed. 
Solutions have to meet the total workforce 
requirements while respecting the maximum 
number of individual working shifts. Over
time is 
allowed, however. Although the problem 
dimensions are very basic, this is one of the few 
research papers which allow flexible starting 
times for the shifts. Solutions for the personnel 
are represented by 7 pairs of integers, giving the 
start and st
op times per day. For real
-
life 
problems, Tanomaru concludes that his heuristic 
mutation operators might be too time consuming. 
Also, the number of constraints that are tackled 
is very low.
 
 
Easton  and Mansour 
[1
9
]
 
developed a 
distributed genetic algorithm for an employee 
staffing and scheduling problem called ‘tour 
scheduling’. The algorithm aims at minimizing the 
number of personnel members to fulfil
l
 
the 
demands. The fitness function represents 
violations of cons
traints and individual solutions 
are improved with local hill climbing operators. 
The genetic algorithm works very well for a set of 
test problems but we think that the model is 
possibly too simple (e.g. no personal 
preferences) for real modern application
s.
 
 
3
. 
METHODOLOGY
 
 
In this paper, constraint programming technique 
was used to solve the nurse scheduling problem.
 
Constraint programming is declarative in nature 
and does not fix information flow in one direction. 
It specifies the properties of the solution to be 
found and has close affinity with object
-
oriented 
paradigm. The constraint programming algorithm 
for solv
ing nurse scheduling problem was 
formulated, implemented using python 
programming language. The implemented 
algorithm was evaluated using runtime and 
fitness value as performance metrics. The 
algorithm was programmed on Windows 
operating system with a syst
em specification of 
8GB memory and CPU of 2.6 GHz. 
 
 
3
.1
 
Formulation of Constraint 
Programming Algorithm
 
 
In formulating a constraint programming problem, 
the constraint algorithm tries to find the best 
solution to the problem. If no solution or 
inconsiste
ncy is found, then one of the variables 
with domain size larger than 1 is selected and a 
new CSP is created for each possible 
assignment of this variable. The following are the 
steps involved in solving a constraint satisfaction 
problem:
 
 

 
Initial variable 
assignment: Each time the 
solver makes a variable assignment, it 
has a couple of choices to make in order 
to select a solution.
 

 
The solver evaluates the solution for 
optimality i.e. fitness value computation
 

 
Backtracking: if the current solution is not 
opt
imal, the solver moves back in the 
search tree to try other variable 
assignment. This is called backtracking.
 

 
Feasible solution: the solver arrives at 
the best feasible solution (solution with 
the best fitness value) when all variable 
has been assigned.
 
 
T
he pseudocode for the CP algorithm is below:
 
 
Procedure 
allocate
-
shift
 
(nurse[], shift
-
type, 
shift
-
num)
 
Discard 
nurses who cannot take up shift
-
type 
for the week
 
--- PAGE 4 ---
 
 
 
 
Alade
 
et al.
;
 
AJRCOS
, 
3
(
2
): 
1
-
8
, 20
19
; Article no.
AJRCOS
.
47983
 
 
 
 
4
 
 
sort nurse[] according to the date of last shift
-
type
 
i = size(nurse[] ) ? shift
-
num
 
if i < 0
 
copy the first i nurses in nurse[] to the end of 
nurse[]
 
endif
 
i=0
 
day=1
 
while shift
-
num > 0
 
current
-
nurse = nurse[i]
 
if current
-
nurse is unavailable for shift
-
type 
on day
 
swap current
-
nurse with one in assigned
-
nurse[]
 
 
if not successful
 
swap current
-
nurs
e with nurse[j] ( j > i )
 
 
endif
 
 
if not successful
 
 
swap current
-
nurse with a discarded nurse
 
 
endif
 
if not successful
 
replace current
-
nurse with one in assigned
-
nurse[]
 
endif
 
 
if not successful
 
output "No shift can be allocated"
 
endif
 
endif
 
assign
 
shift
-
type to current
-
nurse on day
 
insert current
-
nurse into assigned
-
nurse[]
 
increment( i )
 
 
increment( day )
 
decrement( shift
-
num )
 
endwhile
 
endprocedure
 
 
There’s need to highlight the constraints 
associated with nurse scheduling problem. 
Constraints can be classified into two: hard 
constraints and soft constraints. Hard constraints 
are those that cannot be violated and define the 
feasibility of solutions. H
ard constraints are 
concerned with the hospital’s needs as opposed 
to the nurses’ preferences. Soft constraints are 
desirable but not obligatory, and thus can be 
violated. Table 1 shows various constraints 
associated with our constraint programming 
algorit
hm.
 
 
3.2 Mathematical Representation of the 
Problem
 
 
The NSP can be mathematical represented as 
thus:
 
 
 
�
 
×
�
 
�
�
�
�
��
,
�
,
�
�
�
�
�
�
�
�
�
�
�
�
�
�
 
+
 
(
1
−
�
)
×
�
�
�
�
�
��
,
�
,
�
�
�
�
�
�
�
�
�
�
�
�
�
�
 
 
where 
i
 
represent some nurse 
i
.
 
where 
k
 
represents the days.
 
where 
s
 
represents the shifts.
 
 
4. EXPERIMENTAL RESULTS
 
 
The developed algorithm was tested with 14 and 
20 nurses using four different shifts (morning, 
afternoon, night and off). The results for CP 
algorithm are shown in Table 2 and Table 3 
using 14 and 20 nurses
 
respectively. The 
algorithm was tested under four separate runs.
 
 
Table
 
1
.
 
Constraints and their description
 
 
Constraint
 
Description
 
HC1
 
Each day is divided into three 8
-
hour shifts (morning, afternoon and evening).
 
HC2
 
On each 
day, all nurses are assigned to different shifts and one nurse has the 
day off.
 
HC3
 
Each nurse works five or six days a week.
 
HC4
 
No shift is staffed by more than two different nurses in a week.
 
HC5
 
If a nurse works shifts 2 or 3 on a given day, he must
 
also work the same shift 
either the previous day or the following day.
 
 
Table 2
.
 
Result after 4 runs using 14 nurses
 
 
Run
 
Runtime of the Program (sec)
 
Fitness Value
 
1
 
40.75
 
7.87
 
2
 
40.92
 
7.87
 
3
 
40.72
 
6.93
 
4
 
40.73
 
6.12
 
Average
 
40.79
 
7.19
 
--- PAGE 5 ---
 
 
 
 
Alade
 
et al.
;
 
AJRCOS
, 
3
(
2
): 
1
-
8
, 20
19
; Article no.
AJRCOS
.
47983
 
 
 
 
5
 
 
 
Table 3. Result after 4 runs using 20 nurses
 
 
Run
 
Runtime of the Program (sec)
 
Fitness Value
 
1
 
43.90
 
7.87
 
2
 
43.87
 
6.71
 
3
 
43.97
 
7.01
 
4
 
43.92
 
7.21
 
Average
 
43.92
 
7.20
 
The result showed that all hard constraints are fulfilled and 
there’s no unallocated nurses
 
 
Table 4. Shifts generated by constraint programming algorithm for 14 nurses
 
 
Nurse/Day
 
1
 
2
 
3
 
4
 
5
 
6
 
7
 
8
 
9
 
10
 
11
 
12
 
13
 
14
 
15
 
16
 
17
 
18
 
19
 
20
 
21
 
22
 
23
 
24
 
25
 
26
 
27
 
28
 
29
 
N1
 
A
 
N
 
O
 
O
 
N
 
A
 
M
 
M
 
N
 
N
 
N
 
M
 
M
 
M
 
N
 
O
 
O
 
M
 
O
 
A
 
O
 
A
 
N
 
N
 
N
 
N
 
N
 
M
 
A
 
N2
 
O
 
O
 
M
 
N
 
M
 
A
 
N
 
A
 
N
 
N
 
A
 
N
 
M
 
A
 
O
 
A
 
M
 
A
 
O
 
M
 
A
 
A
 
O
 
O
 
N
 
N
 
O
 
A
 
O
 
N3
 
N
 
M
 
O
 
A
 
N
 
N
 
O
 
O
 
O
 
N
 
A
 
A
 
M
 
O
 
A
 
O
 
O
 
O
 
O
 
M
 
N
 
A
 
A
 
M
 
O
 
A
 
A
 
A
 
M
 
N4
 
N
 
N
 
N
 
N
 
O
 
A
 
N
 
M
 
A
 
N
 
A
 
A
 
A
 
O
 
N
 
A
 
O
 
N
 
M
 
O
 
A
 
N
 
A
 
A
 
A
 
N
 
O
 
O
 
O
 
N5
 
A
 
A
 
N
 
A
 
A
 
M
 
A
 
M
 
A
 
A
 
A
 
A
 
N
 
O
 
O
 
M
 
A
 
M
 
A
 
M
 
A
 
M
 
N
 
O
 
O
 
A
 
A
 
M
 
N
 
N6
 
M
 
O
 
A
 
M
 
N
 
A
 
M
 
O
 
O
 
M
 
A
 
M
 
A
 
A
 
O
 
A
 
M
 
N
 
A
 
A
 
N
 
A
 
N
 
A
 
N
 
N
 
O
 
N
 
M
 
N7
 
M
 
O
 
N
 
N
 
M
 
O
 
N
 
A
 
A
 
M
 
O
 
A
 
O
 
M
 
O
 
O
 
M
 
N
 
O
 
O
 
N
 
O
 
M
 
A
 
M
 
O
 
N
 
O
 
O
 
N8
 
A
 
M
 
A
 
N
 
O
 
A
 
M
 
M
 
O
 
O
 
M
 
M
 
A
 
M
 
O
 
N
 
N
 
O
 
A
 
M
 
A
 
N
 
O
 
N
 
A
 
O
 
O
 
M
 
O
 
N9
 
O
 
O
 
O
 
N
 
O
 
O
 
N
 
A
 
M
 
A
 
O
 
A
 
N
 
N
 
A
 
A
 
A
 
M
 
A
 
N
 
O
 
M
 
O
 
N
 
O
 
M
 
O
 
A
 
N
 
N10
 
N
 
O
 
N
 
O
 
A
 
N
 
A
 
N
 
N
 
N
 
O
 
M
 
M
 
A
 
O
 
N
 
M
 
N
 
M
 
O
 
A
 
A
 
A
 
O
 
N
 
O
 
N
 
O
 
A
 
N11
 
O
 
O
 
N
 
M
 
M
 
N
 
O
 
O
 
O
 
N
 
M
 
O
 
A
 
O
 
O
 
O
 
N
 
A
 
A
 
O
 
O
 
M
 
O
 
O
 
O
 
A
 
M
 
O
 
M
 
N12
 
M
 
M
 
N
 
N
 
A
 
A
 
N
 
A
 
N
 
O
 
N
 
M
 
N
 
M
 
N
 
N
 
M
 
N
 
M
 
M
 
O
 
N
 
N
 
N
 
M
 
M
 
A
 
M
 
M
 
N13
 
A
 
M
 
A
 
N
 
A
 
M
 
A
 
O
 
A
 
N
 
N
 
M
 
M
 
A
 
M
 
A
 
N
 
M
 
N
 
N
 
M
 
N
 
O
 
N
 
O
 
N
 
O
 
N
 
M
 
N14
 
M
 
O
 
M
 
A
 
M
 
M
 
A
 
M
 
M
 
O
 
A
 
M
 
O
 
A
 
M
 
N
 
O
 
O
 
O
 
O
 
A
 
A
 
O
 
A
 
N
 
A
 
O
 
O
 
A
 
 
 
 
 
 
 
 
--- PAGE 6 ---
 
 
 
 
Alade
 
et al.
;
 
AJRCOS
, 
3
(
2
): 
1
-
8
, 20
19
; Article no.
AJRCOS
.
47983
 
 
 
 
6
 
 
Table 5
.
 
Shifts generated by constraint programming algorithm for 20 nurses
 
 
Nurse/Day
 
1
 
2
 
3
 
4
 
5
 
6
 
7
 
8
 
9
 
10
 
11
 
12
 
13
 
14
 
15
 
16
 
17
 
18
 
19
 
20
 
21
 
22
 
23
 
24
 
25
 
26
 
27
 
28
 
29
 
N1
 
A
 
N
 
O
 
O
 
N
 
A
 
M
 
M
 
N
 
N
 
N
 
M
 
M
 
M
 
N
 
O
 
O
 
M
 
O
 
A
 
O
 
A
 
N
 
N
 
N
 
N
 
N
 
M
 
A
 
N2
 
O
 
O
 
M
 
N
 
M
 
A
 
N
 
A
 
N
 
N
 
A
 
N
 
M
 
A
 
O
 
A
 
M
 
A
 
O
 
M
 
A
 
A
 
O
 
O
 
N
 
N
 
O
 
A
 
O
 
N3
 
N
 
M
 
O
 
A
 
N
 
N
 
O
 
O
 
O
 
N
 
A
 
A
 
M
 
O
 
A
 
O
 
O
 
O
 
O
 
M
 
N
 
A
 
A
 
M
 
O
 
A
 
A
 
A
 
M
 
N4
 
N
 
N
 
N
 
N
 
O
 
A
 
N
 
M
 
A
 
N
 
A
 
A
 
A
 
O
 
N
 
A
 
O
 
N
 
M
 
O
 
A
 
N
 
A
 
A
 
A
 
N
 
O
 
O
 
O
 
N5
 
A
 
A
 
N
 
A
 
A
 
M
 
A
 
M
 
A
 
A
 
A
 
A
 
N
 
O
 
O
 
M
 
A
 
M
 
A
 
M
 
A
 
M
 
N
 
O
 
O
 
A
 
A
 
M
 
N
 
N6
 
M
 
O
 
A
 
M
 
N
 
A
 
M
 
O
 
O
 
M
 
A
 
M
 
A
 
A
 
O
 
A
 
M
 
N
 
A
 
A
 
N
 
A
 
N
 
A
 
N
 
N
 
O
 
N
 
M
 
N7
 
M
 
O
 
N
 
N
 
M
 
O
 
N
 
A
 
A
 
M
 
O
 
A
 
O
 
M
 
O
 
O
 
M
 
N
 
O
 
O
 
N
 
O
 
M
 
A
 
M
 
O
 
N
 
O
 
O
 
N8
 
A
 
M
 
A
 
N
 
O
 
A
 
M
 
M
 
O
 
O
 
M
 
M
 
A
 
M
 
O
 
N
 
N
 
O
 
A
 
M
 
A
 
N
 
O
 
N
 
A
 
O
 
O
 
M
 
O
 
N9
 
O
 
O
 
O
 
N
 
O
 
O
 
N
 
A
 
M
 
A
 
O
 
A
 
N
 
N
 
A
 
A
 
A
 
M
 
A
 
N
 
O
 
M
 
O
 
N
 
O
 
M
 
O
 
A
 
N
 
N10
 
N
 
O
 
N
 
O
 
A
 
N
 
A
 
N
 
N
 
N
 
O
 
M
 
M
 
A
 
O
 
N
 
M
 
N
 
M
 
O
 
A
 
A
 
A
 
O
 
N
 
O
 
N
 
O
 
A
 
N11
 
O
 
O
 
N
 
M
 
M
 
N
 
O
 
O
 
O
 
N
 
M
 
O
 
A
 
O
 
O
 
O
 
N
 
A
 
A
 
O
 
O
 
M
 
O
 
O
 
O
 
A
 
M
 
O
 
M
 
N12
 
M
 
M
 
N
 
N
 
A
 
A
 
N
 
A
 
N
 
O
 
N
 
M
 
N
 
M
 
N
 
N
 
M
 
N
 
M
 
M
 
O
 
N
 
N
 
N
 
M
 
M
 
A
 
M
 
M
 
N13
 
A
 
M
 
A
 
N
 
A
 
M
 
A
 
O
 
A
 
N
 
N
 
M
 
M
 
A
 
M
 
A
 
N
 
M
 
N
 
N
 
M
 
N
 
O
 
N
 
O
 
N
 
O
 
N
 
M
 
N14
 
M
 
O
 
M
 
A
 
M
 
M
 
A
 
M
 
M
 
O
 
A
 
M
 
O
 
A
 
M
 
N
 
O
 
O
 
O
 
O
 
A
 
A
 
O
 
A
 
N
 
A
 
O
 
O
 
A
 
N15
 
A
 
N
 
N
 
N
 
O
 
M
 
N
 
N
 
M
 
A
 
O
 
A
 
O
 
N
 
O
 
N
 
A
 
O
 
A
 
A
 
N
 
A
 
A
 
O
 
A
 
O
 
N
 
A
 
O
 
N16
 
A
 
M
 
M
 
M
 
A
 
N
 
O
 
O
 
M
 
A
 
N
 
A
 
M
 
N
 
N
 
A
 
M
 
O
 
O
 
M
 
N
 
A
 
O
 
A
 
A
 
N
 
O
 
M
 
O
 
N17
 
N
 
A
 
M
 
A
 
A
 
N
 
N
 
O
 
A
 
N
 
O
 
M
 
A
 
O
 
O
 
O
 
M
 
M
 
N
 
N
 
M
 
M
 
N
 
M
 
M
 
M
 
M
 
A
 
A
 
N18
 
A
 
O
 
N
 
N
 
N
 
A
 
A
 
N
 
A
 
N
 
O
 
M
 
O
 
O
 
M
 
N
 
M
 
N
 
M
 
M
 
M
 
O
 
N
 
O
 
A
 
M
 
M
 
N
 
O
 
N19
 
O
 
O
 
A
 
M
 
O
 
N
 
O
 
A
 
A
 
A
 
A
 
M
 
O
 
O
 
O
 
A
 
M
 
O
 
M
 
N
 
M
 
N
 
A
 
O
 
O
 
N
 
O
 
M
 
M
 
N20
 
N
 
N
 
N
 
O
 
N
 
M
 
N
 
A
 
O
 
N
 
N
 
N
 
N
 
M
 
N
 
O
 
A
 
A
 
A
 
N
 
A
 
N
 
M
 
O
 
M
 
A
 
A
 
M
 
N
 
 
 
--- PAGE 7 ---
 
 
 
 
Alade
 
et al.
;
 
AJRCOS
, 
3
(
2
): 
1
-
8
, 20
19
; Article no.
AJRCOS
.
47983
 
 
 
 
7
 
 
5. DISCUSSION
 
 
Table 4 shows the shifts generated by constraint 
programming (CP) algorithm for 14 nurses. Table 
5 shows the sh
ifts generated by constraint 
programming (CP) algorithm for 20 nurses. It is 
important to know that the CP algorithm was 
tested 4 times with variable number of nurses. A 
schedule that produced manually has shown that 
there is an obviously unbalance shift p
attern for 
the nurses. On the other hand, the schedule 
produced by CP approaches shown more 
balance in giving a shift to the nurses where all 
nurses had assigned to shift morning, afternoon, 
night and off. This led to fitness value equal to 
7.1975. The dev
eloped algorithm using the CP 
approach produce better nurse scheduling due to 
the minimum fitness value. Although there have 
nurses which got less weightage but on the next 
cycle of schedule, the weightage value will be 
maintained back using swap process.
 
 
The CP algorithm developed was able to 
generate schedules for up to 250 nurses. During 
experimentation of the algorithm, we found out 
that the space and time requirement of the 
algorithm increases as the number of input (i.e. 
nurses) increase. One interes
ting feature of the 
CP algorithm is that, more constraints can be 
added to improve the quality of the generated 
solution.
 
 
Table 2 and 
Table 
3 shows the result of the 
algorithm experimentation with 14 nurses and 20 
nurses respectively. From 
Table 
2 and 
Table 
3, 
we can see that the time it took the CP algorithm 
to generate the schedule for 20 nurses is larger 
than the time it took it to generate the schedule 
for 14 nurses.
 
 
6
. 
CONCLUSION
 
 
An effective and practical way of generating 
nurse schedule is vita
l in order to ensure the 
effectiveness of the operation in the hospital.
 
 
In this paper, constraint programming (CP) 
technique was used to solve nurse scheduling 
problem (NSP). In regards with the result 
obtained after various test on different number of 
n
urses, the CP technique shows its ability in 
finding optimal solution to NSP with higher 
footprint on computational resources. The CP 
technique can be summarily described below as:
 
 
•
 
CP is a general technique and can 
encapsulate a lot of work.
 
•
 
CP allows the
 
use of symbolic 
representation.
 
•
 
The performance of the CP algorithm 
depends on the number input and 
available computational resources.
 
 
7
.
 
FURTHER WORK
 
 
After reviewing the performance of CP technique 
on NSP, the following future studies can be 
done:
 
 
•
 
Add
 
more constraints (e.g. taking the level 
and experience of nurses into 
consideration.) to the algorithm.
 
•
 
Evaluate the performance of CP algorithm 
with other scheduling algorithms to solve 
nurse scheduling problem.
 
•
 
Implement the CP algorithm on GPU 
(graphics processing unit) to minimize the 
footprint on system resources and also 
provide GUI (graphical user interface) for 
easy use by naive users
.
 
 
COMPETING INTERESTS
 
 
Authors have declared that no competing 
interests exist.
 
 
REFERENCES
 
 
1.
 
Rossi F, Beek
 
P
,
 
Walsh T. Handbook of 
Constraint Programming
.
 
2006:32(3):672
-
695.
 
2.
 
Burke EK
, De Causmaecker
 
P
,
 
Vanden 
Berghe G
,
 
Van Landegem H. The state of 
the art of 
Nurse Rostering
.
 
Journal of 
Scheduling. 2004:
7
:
441
–
499.
 
3.
 
Ernst AT, Jiang H, Krishnamoorthy M
,
 
Sier 
D.
 
Staff scheduling and rostering: A review 
of applications, methods and models, 
European 
Journal of Operational
 
Research
. 
 
2004
;
3
–
27.
 
4.
 
Ikegami
 
Niwa
 
A.
 
A Subproblem
-
centric 
Model and Approach to the Nurse 
Scheduling Pro
blem, Mathematical 
Programming. 2003
;
97
(
3
):
517
-
541
.
 
5.
 
Weil
 
G
, Heus
 
K
, Francois
 
P
, Poujade
 
M
. 
Constraint programming for nurse 
scheduling. IEEE Engi
neering in Medicine 
and Biology. 1995
;
417
-
422.
 
6.
 
De Grano 
L, 
Medeiros DJ
,
 
Eitel D. 
Accomodating Individual preference
s in 
nurse scheduling via Auctions an
d 
optimization. 
Health Care Manag
ement
 
Sci
ence
.
 
2009
;
12:
228
-
242
.
 
 
--- PAGE 8 ---
 
 
 
 
Alade
 
et al.
;
 
AJRCOS
, 
3
(
2
): 
1
-
8
, 20
19
; Article no.
AJRCOS
.
47983
 
 
 
 
8
 
 
7.
 
Abernathy WJ, Baloff
 
N
, Hershey
 
JC
, 
Wandel
 
S
. A three
-
stage manpower 
planning and scheduling model: A service
-
sector example. Operations Research 
1973
;
22:693
–
711.
 
8.
 
Arthur
 
JL
.
 
Contributions to the Theory and 
Applications of Goal Programming
.
 
Unpublished 
PhD dissertation, School of 
Industrial Engineering, Purdue University, 
West Lafayette.
 
9.
 
Darmoni SJ, Fajner A, Mahé N, Leforestier 
A, Vondracek M, Stelian O, Baldenweck 
Horoplan: 
Computer
-
assisted nurse 
scheduling using constraint based 
programming. Journal of the Society for 
Health Systems. 1995
;
5:41
-
54
 
10.
 
Burke
 
EK
, Bykov
 
Y
, Petrovic
 
S.
 
A 
multicriteria approach to examination 
timetabling, 
Burke EK
, 
Erben W. 
(
Eds
.): 
Practice 
and 
theory of automated 
timetabling
, Third International 
Conference, Konstanz, Springer
.
 
2000
;
118
 
-
131
 
11.
 
Warner
 
D
M,
 
Prawda
 
J. A 
mathematical 
programming model for scheduling nursing 
personnel in a hospital
.
 
Journal of 
Management Science
.
 
1972
;
19
:4:
411
-
422.
 
12.
 
Rosenbloom
 
ES,
 
Goertzen
 
NF
. 
Cyclic 
nurse scheduling. 
European Journal of 
Operational Research
.
 
1987
;
31
(
1
):
19
-
23. 
 
13.
 
Jaumard Brigitte, Semet Frederic and 
Tsevi Vovor
.
 
A generalized linear 
programming model for nurse scheduling
.
 
European Journal of Operational
 
Research
.
1998
;
107(1):1
-
18
 
14.
 
Cheng 
BMW,
 
Wu
 
JCK
. Nursing staff 
rostering using ILOG solver. Final year 
project report, Department of Computer 
Science and Engineering, The Chinese 
University of Hong Kong
;
 
1996.
 
15.
 
Smith 
I
D
,
 
Wiggins A
. 
A computer
-
based 
nurse 
scheduling system, computers and 
Operations Research. 1977
;
4(3):195
-
212
.
 
16.
 
Berrada
 
J
,
 
Ferland P
,
 
Michelon
 
: A Multi
-
Objective Approach to Nurse Scheduling 
with both Hard and Soft Constraints, 
Socio
-
Eco
nomic Planning Science
.
 
1996:
 
183
-
193
.
 
17.
 
Dowsland 
K
,
 
Aickelin
 
U
: Exploiting problem 
structure in a genetic algorithm approach 
to a nurse rostering problem, Journal of 
Scheduling
.
 
2000
;
3
:
139
-
153.
 
18.
 
Tanomaru Julio
.
 
Staff scheduling by a 
genetic algorithm with heuristic operators
.
 
Conference: Systems, Man and 
Cyb
ernetics, 1995. Intelligent Systems for 
the 21st Century., IEEE International 
Conference
.
 
1995;
3
:456
-
461
.
 
19.
 
Easton 
FF
,
 
Mansour 
N. 
 
A 
distributed 
genetic algorithm for deterministic and 
stochastic labor scheduling problems
. 
European Journal of Operational 
Research
.
 
1999
;
118(3)
:
505
-
523
.
 
 
______________________
________
___________________________________________________
 
© 20
1
9
 
Alade et al.;
 
This is an Open Access article distributed under the terms of the Creative Commons Attribution License 
(
http://creativecommons.org/licenses/by/4.0
), which permits unrestricted use, distribution, and
 
reproduction in any medium, 
provided the original work is properly cited.
 
 
 
 
 
Peer
-
review history:
 
The peer review history for this paper can be accessed here:
 
http://www.sdiarticle3.com/review
-
history/47983
 


```

```python
import fitz # PyMuPDF

doc = fitz.open('Amusat322019AJRCOS47983.pdf')
page = doc[3] # page 4 (0-indexed 3)
blocks = page.get_text("blocks")
for b in blocks:
    if "Mathematical Representation" in b[4] or "3.2" in b[4] or "Diks" in b[4] or "where" in b[4]:
        print(b)
        print("---")

# Let's also look at raw text or words around that area
rect = fitz.Rect(0, 300, 300, 600) # search left column roughly
text_page = page.get_text("text")
lines = text_page.split('\n')
for i, line in enumerate(lines):
    if "3.2" in line or "Mathematical" in line:
        for j in range(max(0, i-2), min(len(lines), i+25)):
            print(f"{j}: {lines[j]}")


```

```text
Traceback (most recent call last):
  File "<xbox-string>", line 1, in <module>
    import fitz # PyMuPDF
ModuleNotFoundError: No module named 'fitz'


```

```python
import pdfplumber

with pdfplumber.open('Amusat322019AJRCOS47983.pdf') as pdf:
    page = pdf.pages[3]
    text = page.extract_text(layout=False)
    print("PAGE 4 TEXT:")
    print(text)
    print("\n--- EXTRACT WORDS AROUND 3.2 ---")
    words = page.extract_words()
    math_words = [w for w in words if w['top'] > 300 and w['top'] < 550 and w['x0'] < 300]
    for w in sorted(math_words, key=lambda x: (x['top'], x['x0'])):
        print(f"{w['text']} (x0={w['x0']:.1f}, top={w['top']:.1f}, font={w.get('fontname')})")


```

```text
Traceback (most recent call last):
  File "<xbox-string>", line 1, in <module>
    import pdfplumber
ModuleNotFoundError: No module named 'pdfplumber'


```

```python
import sys
for mod in ['pypdf', 'PyPDF2', 'pdfminer', 'weasyprint', 'PIL']:
    try:
        __import__(mod)
        print(f"{mod}: available")
    except ImportError:
        print(f"{mod}: NOT available")


```

```text
pypdf: available
PyPDF2: available
pdfminer: available
weasyprint: available
PIL: available


```

```python
from pdfminer.high_level import extract_pages
from pdfminer.layout import LTTextContainer, LTChar, LTTextLine

pages = list(extract_pages('Amusat322019AJRCOS47983.pdf'))
page4 = pages[3]

for element in page4:
    if isinstance(element, LTTextContainer):
        text = element.get_text()
        if "Mathematical" in text or "Diks" in text or "where" in text or "3.2" in text or "max" in text or "min" in text:
            print(f"BBOX: {element.bbox}")
            print(f"TEXT:\n{text}")
            # print individual characters
            for text_line in element:
                if isinstance(text_line, LTTextLine):
                    chars = "".join([c.get_text() if isinstance(c, LTChar) else '' for c in text_line])
                    fonts = set([c.fontname if isinstance(c, LTChar) else '' for c in text_line])
                    print(f"  Line: {chars.strip()} | fonts: {fonts}")


```

```text
BBOX: (313.08304499999997, 567.2044040000001, 521.5073346449999, 695.7342199999998)
TEXT:
There’s  need 
the  constraints 
to  highlight 
associated  with  nurse  scheduling  problem. 
Constraints  can  be  classified  into  two:  hard 
constraints and soft constraints. Hard constraints 
are those that cannot be violated and define the 
feasibility  of  solutions.  Hard  constraints  are 
concerned with the hospital’s needs as opposed 
to  the  nurses’  preferences.  Soft  constraints  are 
desirable  but  not  obligatory,  and  thus  can  be 
violated.  Table  1  shows  various  constraints 
associated  with  our  constraint  programming 
algorithm. 

  Line: There’s need | fonts: {'', 'FPWNYH+Arial'}
  Line: the constraints | fonts: {'', 'FPWNYH+Arial'}
  Line: to highlight | fonts: {'', 'FPWNYH+Arial'}
  Line: associated with nurse scheduling problem. | fonts: {'', 'FPWNYH+Arial'}
  Line: Constraints can be classified into two: hard | fonts: {'', 'FPWNYH+Arial'}
  Line: constraints and soft constraints. Hard constraints | fonts: {'', 'FPWNYH+Arial'}
  Line: are those that cannot be violated and define the | fonts: {'', 'FPWNYH+Arial'}
  Line: feasibility of solutions. Hard constraints are | fonts: {'', 'FPWNYH+Arial'}
  Line: concerned with the hospital’s needs as opposed | fonts: {'', 'FPWNYH+Arial'}
  Line: to the nurses’ preferences. Soft constraints are | fonts: {'', 'FPWNYH+Arial'}
  Line: desirable but not obligatory, and thus can be | fonts: {'', 'FPWNYH+Arial'}
  Line: violated. Table 1 shows various constraints | fonts: {'', 'FPWNYH+Arial'}
  Line: associated with our constraint programming | fonts: {'', 'FPWNYH+Arial'}
  Line: algorithm. | fonts: {'', 'FPWNYH+Arial'}
BBOX: (313.09402500000004, 546.590492, 521.8366668750001, 556.9864920000001)
TEXT:
3.2  Mathematical  Representation  of  the 

  Line: 3.2 Mathematical Representation of the | fonts: {'', 'FPOLBG+Arial Bold'}
BBOX: (330.01204499999994, 406.03566799999993, 464.503545, 437.15519)
TEXT:
where i represent some nurse i. 
where k represents the days. 
where s represents the shifts. 

  Line: where i represent some nurse i. | fonts: {'', 'FPZQSR+Arial Italic', 'FPWNYH+Arial'}
  Line: where k represents the days. | fonts: {'', 'FPZQSR+Arial Italic', 'FPWNYH+Arial'}
  Line: where s represents the shifts. | fonts: {'', 'FPZQSR+Arial Italic', 'FPWNYH+Arial'}


```

```python
for element in page4:
    if hasattr(element, 'bbox'):
        x0, y0, x1, y1 = element.bbox
        if 420 <= y0 <= 550:
            print(f"BBOX: {element.bbox}, Type: {type(element)}")
            if isinstance(element, LTTextContainer):
                print(f"TEXT: {repr(element.get_text())}")
                for line in element:
                    for char in line:
                        if isinstance(char, LTChar):
                            print(f"  char: {repr(char.get_text())}, font: {char.fontname}, size: {char.size}, pos: ({char.x0:.1f}, {char.y0:.1f})")


```

```text
BBOX: (313.09402500000004, 546.590492, 521.8366668750001, 556.9864920000001), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '3.2  Mathematical  Representation  of  the \n'
  char: '3', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (313.1, 546.6)
  char: '.', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (318.9, 546.6)
  char: '2', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (321.6, 546.6)
  char: ' ', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (327.4, 546.6)
  char: 'M', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (333.6, 546.6)
  char: 'a', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (342.5, 546.6)
  char: 't', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (348.3, 546.6)
  char: 'h', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (351.8, 546.6)
  char: 'e', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (358.1, 546.6)
  char: 'm', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (363.7, 546.6)
  char: 'a', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (373.0, 546.6)
  char: 't', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (378.7, 546.6)
  char: 'i', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (382.2, 546.6)
  char: 'c', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (385.1, 546.6)
  char: 'a', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (390.9, 546.6)
  char: 'l', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (396.6, 546.6)
  char: ' ', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (399.4, 546.6)
  char: 'R', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (405.6, 546.6)
  char: 'e', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (413.1, 546.6)
  char: 'p', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (418.9, 546.6)
  char: 'r', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (425.2, 546.6)
  char: 'e', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (429.2, 546.6)
  char: 's', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (435.0, 546.6)
  char: 'e', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (440.8, 546.6)
  char: 'n', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (446.5, 546.6)
  char: 't', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (452.9, 546.6)
  char: 'a', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (456.4, 546.6)
  char: 't', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (462.2, 546.6)
  char: 'i', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (465.6, 546.6)
  char: 'o', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (468.5, 546.6)
  char: 'n', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (474.7, 546.6)
  char: ' ', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (481.1, 546.6)
  char: 'o', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (487.3, 546.6)
  char: 'f', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (493.7, 546.6)
  char: ' ', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (497.2, 546.6)
  char: 't', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (503.4, 546.6)
  char: 'h', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (506.9, 546.6)
  char: 'e', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (513.1, 546.6)
  char: ' ', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (518.9, 546.6)
BBOX: (334.32975000000005, 534.707864, 378.636, 545.103864), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: 'Problem \n'
  char: 'P', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (334.3, 534.7)
  char: 'r', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (341.3, 534.7)
  char: 'o', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (345.3, 534.7)
  char: 'b', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (351.7, 534.7)
  char: 'l', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (358.1, 534.7)
  char: 'e', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (360.9, 534.7)
  char: 'm', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (366.6, 534.7)
  char: ' ', font: FPOLBG+Arial Bold, size: 10.396000000000072, pos: (375.7, 534.7)
BBOX: (313.08304499999997, 504.3182089999999, 521.502481665, 524.6143649999999), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: 'The  NSP  can  be  mathematical  represented  as \nthus:  \n'
  char: 'T', font: FPWNYH+Arial, size: 9.378999999999905, pos: (313.1, 515.2)
  char: 'h', font: FPWNYH+Arial, size: 9.378999999999905, pos: (318.7, 515.2)
  char: 'e', font: FPWNYH+Arial, size: 9.378999999999905, pos: (324.0, 515.2)
  char: ' ', font: FPWNYH+Arial, size: 9.378999999999905, pos: (329.2, 515.2)
  char: 'N', font: FPWNYH+Arial, size: 9.378999999999905, pos: (334.1, 515.2)
  char: 'S', font: FPWNYH+Arial, size: 9.378999999999905, pos: (340.7, 515.2)
  char: 'P', font: FPWNYH+Arial, size: 9.378999999999905, pos: (347.0, 515.2)
  char: ' ', font: FPWNYH+Arial, size: 9.378999999999905, pos: (353.3, 515.2)
  char: 'c', font: FPWNYH+Arial, size: 9.378999999999905, pos: (358.1, 515.2)
  char: 'a', font: FPWNYH+Arial, size: 9.378999999999905, pos: (362.8, 515.2)
  char: 'n', font: FPWNYH+Arial, size: 9.378999999999905, pos: (367.9, 515.2)
  char: ' ', font: FPWNYH+Arial, size: 9.378999999999905, pos: (373.2, 515.2)
  char: 'b', font: FPWNYH+Arial, size: 9.378999999999905, pos: (377.9, 515.2)
  char: 'e', font: FPWNYH+Arial, size: 9.378999999999905, pos: (383.1, 515.2)
  char: ' ', font: FPWNYH+Arial, size: 9.378999999999905, pos: (388.3, 515.2)
  char: 'm', font: FPWNYH+Arial, size: 9.378999999999905, pos: (393.0, 515.2)
  char: 'a', font: FPWNYH+Arial, size: 9.378999999999905, pos: (400.9, 515.2)
  char: 't', font: FPWNYH+Arial, size: 9.378999999999905, pos: (406.2, 515.2)
  char: 'h', font: FPWNYH+Arial, size: 9.378999999999905, pos: (408.8, 515.2)
  char: 'e', font: FPWNYH+Arial, size: 9.378999999999905, pos: (414.1, 515.2)
  char: 'm', font: FPWNYH+Arial, size: 9.378999999999905, pos: (419.3, 515.2)
  char: 'a', font: FPWNYH+Arial, size: 9.378999999999905, pos: (427.2, 515.2)
  char: 't', font: FPWNYH+Arial, size: 9.378999999999905, pos: (432.4, 515.2)
  char: 'i', font: FPWNYH+Arial, size: 9.378999999999905, pos: (435.0, 515.2)
  char: 'c', font: FPWNYH+Arial, size: 9.378999999999905, pos: (437.2, 515.2)
  char: 'a', font: FPWNYH+Arial, size: 9.378999999999905, pos: (441.7, 515.2)
  char: 'l', font: FPWNYH+Arial, size: 9.378999999999905, pos: (447.1, 515.2)
  char: ' ', font: FPWNYH+Arial, size: 9.378999999999905, pos: (449.2, 515.2)
  char: 'r', font: FPWNYH+Arial, size: 9.378999999999905, pos: (453.8, 515.2)
  char: 'e', font: FPWNYH+Arial, size: 9.378999999999905, pos: (457.0, 515.2)
  char: 'p', font: FPWNYH+Arial, size: 9.378999999999905, pos: (462.2, 515.2)
  char: 'r', font: FPWNYH+Arial, size: 9.378999999999905, pos: (467.4, 515.2)
  char: 'e', font: FPWNYH+Arial, size: 9.378999999999905, pos: (470.6, 515.2)
  char: 's', font: FPWNYH+Arial, size: 9.378999999999905, pos: (475.9, 515.2)
  char: 'e', font: FPWNYH+Arial, size: 9.378999999999905, pos: (480.5, 515.2)
  char: 'n', font: FPWNYH+Arial, size: 9.378999999999905, pos: (485.7, 515.2)
  char: 't', font: FPWNYH+Arial, size: 9.378999999999905, pos: (490.9, 515.2)
  char: 'e', font: FPWNYH+Arial, size: 9.378999999999905, pos: (493.7, 515.2)
  char: 'd', font: FPWNYH+Arial, size: 9.378999999999905, pos: (498.8, 515.2)
  char: ' ', font: FPWNYH+Arial, size: 9.378999999999905, pos: (504.0, 515.2)
  char: 'a', font: FPWNYH+Arial, size: 9.378999999999905, pos: (508.8, 515.2)
  char: 's', font: FPWNYH+Arial, size: 9.378999999999905, pos: (514.0, 515.2)
  char: ' ', font: FPWNYH+Arial, size: 9.378999999999905, pos: (518.9, 515.2)
  char: 't', font: FPWNYH+Arial, size: 9.379000000000019, pos: (313.1, 504.3)
  char: 'h', font: FPWNYH+Arial, size: 9.379000000000019, pos: (315.6, 504.3)
  char: 'u', font: FPWNYH+Arial, size: 9.379000000000019, pos: (320.8, 504.3)
  char: 's', font: FPWNYH+Arial, size: 9.379000000000019, pos: (326.2, 504.3)
  char: ':', font: FPWNYH+Arial, size: 9.379000000000019, pos: (330.9, 504.3)
  char: ' ', font: FPWNYH+Arial, size: 9.379000000000019, pos: (333.4, 504.3)
  char: ' ', font: FPWNYH+Arial, size: 9.379000000000019, pos: (336.1, 504.3)
BBOX: (360.941424, 491.091446, 362.979316, 496.289446), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00\n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (360.9, 491.1)
BBOX: (371.26118399999996, 491.091446, 375.01382399999994, 496.289446), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00\n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (371.3, 491.1)
BBOX: (383.019456, 491.091446, 385.90169199999997, 496.289446), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00\n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (383.0, 491.1)
BBOX: (330.009056, 479.403291, 412.11653599999994, 486.974291), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00  × \x00  \x00\x00 \x00 \x00 \x00\x00, \x00, \x00\n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (330.0, 479.4)
  char: ' ', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (334.8, 479.4)
  char: '×', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (338.0, 479.4)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (345.1, 479.4)
  char: ' ', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (349.6, 479.4)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (352.5, 479.4)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (357.0, 479.4)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (368.2, 479.4)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (379.6, 479.4)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (390.9, 479.4)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (396.1, 479.4)
  char: ',', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (398.6, 479.4)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (401.4, 479.4)
  char: ',', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (405.9, 479.4)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (408.6, 479.4)
BBOX: (412.32911199999995, 479.403291, 453.28036, 487.21656299999995), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00   +  (1 − \x00)\n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (412.3, 479.4)
  char: ' ', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (417.7, 479.4)
  char: '+', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (420.2, 479.4)
  char: ' ', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (426.6, 479.4)
  char: '(', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (429.1, 479.6)
  char: '1', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (432.3, 479.4)
  char: '−', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (438.1, 479.4)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (445.3, 479.4)
  char: ')', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (450.1, 479.6)
BBOX: (357.579684, 470.21108000000004, 366.356692, 475.40908), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00\x00\x00\n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (357.6, 470.2)
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (359.6, 470.2)
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (363.3, 470.2)
BBOX: (368.13919599999997, 470.21108000000004, 378.35471599999994, 475.40908), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00\x00\x00\n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (368.1, 470.2)
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (371.6, 470.2)
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (375.3, 470.2)
BBOX: (379.77759199999997, 470.21108000000004, 389.27906799999994, 475.40908), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00\x00\x00\n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (379.8, 470.2)
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (382.4, 470.2)
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (386.3, 470.2)
BBOX: (419.737996, 465.771988, 421.775888, 470.969988), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00\n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (419.7, 465.8)
BBOX: (430.057756, 465.771988, 433.81039599999997, 470.969988), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00\n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (430.1, 465.8)
BBOX: (441.816028, 465.771988, 444.698264, 470.969988), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00\n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (441.8, 465.8)
BBOX: (397.813208, 454.085867, 470.91657599999996, 461.656867), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '× \x00 \x00\x00 \x00 \x00 \x00\x00, \x00, \x00\n'
  char: '×', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (397.8, 454.1)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (404.8, 454.1)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (411.1, 454.1)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (415.8, 454.1)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (427.1, 454.1)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (438.4, 454.1)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (449.5, 454.1)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (454.9, 454.1)
  char: ',', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (457.4, 454.1)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (460.2, 454.1)
  char: ',', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (464.7, 454.1)
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (467.4, 454.1)
BBOX: (471.015272, 454.085867, 477.36218399999996, 461.656867), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00 \n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (471.0, 454.1)
  char: ' ', font: FPPTQH+Cambria Math, size: 7.5709999999999695, pos: (475.7, 454.1)
BBOX: (416.25638, 444.89162200000004, 425.1532639999999, 450.089622), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00\x00\x00\n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (416.3, 444.9)
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (418.3, 444.9)
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (422.1, 444.9)
BBOX: (427.055644, 444.89162200000004, 437.031412, 450.089622), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00\x00\x00\n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (427.1, 444.9)
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (430.3, 444.9)
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (434.0, 444.9)
BBOX: (438.69404, 444.89162200000004, 448.07563999999996, 450.089622), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
TEXT: '\x00\x00\x00\n'
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (438.7, 444.9)
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (441.2, 444.9)
  char: '\x00', font: FPPTQH+Cambria Math, size: 5.197999999999979, pos: (445.1, 444.9)
BBOX: (313.086488, 526.0557929999999, 315.19706399999995, 533.6267929999999), Type: <class 'pdfminer.layout.LTTextLineHorizontal'>
TEXT: ' \n'


```

```python
for element in page4:
    if hasattr(element, 'bbox'):
        x0, y0, x1, y1 = element.bbox
        if 420 <= y0 <= 560:
            print(f"BBOX: {element.bbox}, Type: {type(element)}")
            if hasattr(element, '__iter__'):
                for item in element:
                    print(f"  sub: {type(item)}, bbox: {item.bbox}")
                    if hasattr(item, '__iter__'):
                        chars = "".join([c.get_text() for c in item if hasattr(c, 'get_text')])
                        print(f"    chars: {repr(chars)}")
            if hasattr(element, 'get_text'):
                print(f"  TEXT: {repr(element.get_text())}")


```

```text
BBOX: (313.09402500000004, 546.590492, 521.8366668750001, 556.9864920000001), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (313.09402500000004, 546.590492, 521.8366668750001, 556.9864920000001)
    chars: '3.2  Mathematical  Representation  of  the \n'
  TEXT: '3.2  Mathematical  Representation  of  the \n'
BBOX: (334.32975000000005, 534.707864, 378.636, 545.103864), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (334.32975000000005, 534.707864, 378.636, 545.103864)
    chars: 'Problem \n'
  TEXT: 'Problem \n'
BBOX: (313.08304499999997, 504.3182089999999, 521.502481665, 524.6143649999999), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (313.08304499999997, 515.235365, 521.502481665, 524.6143649999999)
    chars: 'The  NSP  can  be  mathematical  represented  as \n'
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (313.08304499999997, 504.3182089999999, 338.73988499999996, 513.6972089999999)
    chars: 'thus:  \n'
  TEXT: 'The  NSP  can  be  mathematical  represented  as \nthus:  \n'
BBOX: (360.941424, 491.091446, 362.979316, 496.289446), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (360.941424, 491.091446, 362.979316, 496.289446)
    chars: '\x00\n'
  TEXT: '\x00\n'
BBOX: (371.26118399999996, 491.091446, 375.01382399999994, 496.289446), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (371.26118399999996, 491.091446, 375.01382399999994, 496.289446)
    chars: '\x00\n'
  TEXT: '\x00\n'
BBOX: (383.019456, 491.091446, 385.90169199999997, 496.289446), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (383.019456, 491.091446, 385.90169199999997, 496.289446)
    chars: '\x00\n'
  TEXT: '\x00\n'
BBOX: (330.009056, 479.403291, 412.11653599999994, 486.974291), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (330.009056, 479.403291, 412.11653599999994, 486.974291)
    chars: '\x00  × \x00  \x00\x00 \x00 \x00 \x00\x00, \x00, \x00\n'
  TEXT: '\x00  × \x00  \x00\x00 \x00 \x00 \x00\x00, \x00, \x00\n'
BBOX: (412.32911199999995, 479.403291, 453.28036, 487.21656299999995), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (412.32911199999995, 479.403291, 453.28036, 487.21656299999995)
    chars: '\x00   +  (1 − \x00)\n'
  TEXT: '\x00   +  (1 − \x00)\n'
BBOX: (357.579684, 470.21108000000004, 366.356692, 475.40908), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (357.579684, 470.21108000000004, 366.356692, 475.40908)
    chars: '\x00\x00\x00\n'
  TEXT: '\x00\x00\x00\n'
BBOX: (368.13919599999997, 470.21108000000004, 378.35471599999994, 475.40908), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (368.13919599999997, 470.21108000000004, 378.35471599999994, 475.40908)
    chars: '\x00\x00\x00\n'
  TEXT: '\x00\x00\x00\n'
BBOX: (379.77759199999997, 470.21108000000004, 389.27906799999994, 475.40908), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (379.77759199999997, 470.21108000000004, 389.27906799999994, 475.40908)
    chars: '\x00\x00\x00\n'
  TEXT: '\x00\x00\x00\n'
BBOX: (419.737996, 465.771988, 421.775888, 470.969988), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (419.737996, 465.771988, 421.775888, 470.969988)
    chars: '\x00\n'
  TEXT: '\x00\n'
BBOX: (430.057756, 465.771988, 433.81039599999997, 470.969988), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (430.057756, 465.771988, 433.81039599999997, 470.969988)
    chars: '\x00\n'
  TEXT: '\x00\n'
BBOX: (441.816028, 465.771988, 444.698264, 470.969988), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (441.816028, 465.771988, 444.698264, 470.969988)
    chars: '\x00\n'
  TEXT: '\x00\n'
BBOX: (397.813208, 454.085867, 470.91657599999996, 461.656867), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (397.813208, 454.085867, 470.91657599999996, 461.656867)
    chars: '× \x00 \x00\x00 \x00 \x00 \x00\x00, \x00, \x00\n'
  TEXT: '× \x00 \x00\x00 \x00 \x00 \x00\x00, \x00, \x00\n'
BBOX: (471.015272, 454.085867, 477.36218399999996, 461.656867), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (471.015272, 454.085867, 477.36218399999996, 461.656867)
    chars: '\x00 \n'
  TEXT: '\x00 \n'
BBOX: (416.25638, 444.89162200000004, 425.1532639999999, 450.089622), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (416.25638, 444.89162200000004, 425.1532639999999, 450.089622)
    chars: '\x00\x00\x00\n'
  TEXT: '\x00\x00\x00\n'
BBOX: (427.055644, 444.89162200000004, 437.031412, 450.089622), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (427.055644, 444.89162200000004, 437.031412, 450.089622)
    chars: '\x00\x00\x00\n'
  TEXT: '\x00\x00\x00\n'
BBOX: (438.69404, 444.89162200000004, 448.07563999999996, 450.089622), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  sub: <class 'pdfminer.layout.LTTextLineHorizontal'>, bbox: (438.69404, 444.89162200000004, 448.07563999999996, 450.089622)
    chars: '\x00\x00\x00\n'
  TEXT: '\x00\x00\x00\n'
BBOX: (313.086488, 558.4596729999998, 315.19706399999995, 566.0306729999999), Type: <class 'pdfminer.layout.LTTextLineHorizontal'>
  sub: <class 'pdfminer.layout.LTChar'>, bbox: (313.086488, 558.4596729999998, 315.19706399999995, 566.0306729999999)


```

```python
for element in page4:
    if hasattr(element, 'bbox'):
        x0, y0, x1, y1 = element.bbox
        if 420 <= y0 <= 560:
            print(f"BBOX: {element.bbox}, Type: {type(element)}")
            if hasattr(element, 'get_text'):
                print(f"  TEXT: {repr(element.get_text())}")


```

```text
BBOX: (313.09402500000004, 546.590492, 521.8366668750001, 556.9864920000001), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '3.2  Mathematical  Representation  of  the \n'
BBOX: (334.32975000000005, 534.707864, 378.636, 545.103864), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: 'Problem \n'
BBOX: (313.08304499999997, 504.3182089999999, 521.502481665, 524.6143649999999), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: 'The  NSP  can  be  mathematical  represented  as \nthus:  \n'
BBOX: (360.941424, 491.091446, 362.979316, 496.289446), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00\n'
BBOX: (371.26118399999996, 491.091446, 375.01382399999994, 496.289446), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00\n'
BBOX: (383.019456, 491.091446, 385.90169199999997, 496.289446), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00\n'
BBOX: (330.009056, 479.403291, 412.11653599999994, 486.974291), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00  × \x00  \x00\x00 \x00 \x00 \x00\x00, \x00, \x00\n'
BBOX: (412.32911199999995, 479.403291, 453.28036, 487.21656299999995), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00   +  (1 − \x00)\n'
BBOX: (357.579684, 470.21108000000004, 366.356692, 475.40908), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00\x00\x00\n'
BBOX: (368.13919599999997, 470.21108000000004, 378.35471599999994, 475.40908), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00\x00\x00\n'
BBOX: (379.77759199999997, 470.21108000000004, 389.27906799999994, 475.40908), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00\x00\x00\n'
BBOX: (419.737996, 465.771988, 421.775888, 470.969988), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00\n'
BBOX: (430.057756, 465.771988, 433.81039599999997, 470.969988), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00\n'
BBOX: (441.816028, 465.771988, 444.698264, 470.969988), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00\n'
BBOX: (397.813208, 454.085867, 470.91657599999996, 461.656867), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '× \x00 \x00\x00 \x00 \x00 \x00\x00, \x00, \x00\n'
BBOX: (471.015272, 454.085867, 477.36218399999996, 461.656867), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00 \n'
BBOX: (416.25638, 444.89162200000004, 425.1532639999999, 450.089622), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00\x00\x00\n'
BBOX: (427.055644, 444.89162200000004, 437.031412, 450.089622), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00\x00\x00\n'
BBOX: (438.69404, 444.89162200000004, 448.07563999999996, 450.089622), Type: <class 'pdfminer.layout.LTTextBoxHorizontal'>
  TEXT: '\x00\x00\x00\n'
BBOX: (313.086488, 558.4596729999998, 315.19706399999995, 566.0306729999999), Type: <class 'pdfminer.layout.LTTextLineHorizontal'>
  TEXT: ' \n'
BBOX: (313.086488, 526.0557929999999, 315.19706399999995, 533.6267929999999), Type: <class 'pdfminer.layout.LTTextLineHorizontal'>
  TEXT: ' \n'
BBOX: (313.076936, 496.747322, 314.903952, 503.30132199999997), Type: <class 'pdfminer.layout.LTTextLineHorizontal'>
  TEXT: ' \n'
BBOX: (329.999836, 438.54780200000005, 331.82685200000003, 445.101802), Type: <class 'pdfminer.layout.LTTextLineHorizontal'>
  TEXT: ' \n'


```

```python
for element in page4:
    if hasattr(element, 'bbox'):
        x0, y0, x1, y1 = element.bbox
        if 440 <= y0 <= 500 and x0 > 300:
            if hasattr(element, '__iter__'):
                for item in element:
                    if hasattr(item, '__iter__'):
                        for c in item:
                            if isinstance(c, LTChar):
                                print(f"char: {repr(c.get_text())}, font: {c.fontname}, cid: {getattr(c, 'cid', None)}, byte: {ord(c.get_text()) if len(c.get_text())==1 else None}")


```

```text
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: ' ', font: FPPTQH+Cambria Math, cid: None, byte: 32
char: '×', font: FPPTQH+Cambria Math, cid: None, byte: 215
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: ' ', font: FPPTQH+Cambria Math, cid: None, byte: 32
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: ',', font: FPPTQH+Cambria Math, cid: None, byte: 44
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: ',', font: FPPTQH+Cambria Math, cid: None, byte: 44
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: ' ', font: FPPTQH+Cambria Math, cid: None, byte: 32
char: '+', font: FPPTQH+Cambria Math, cid: None, byte: 43
char: ' ', font: FPPTQH+Cambria Math, cid: None, byte: 32
char: '(', font: FPPTQH+Cambria Math, cid: None, byte: 40
char: '1', font: FPPTQH+Cambria Math, cid: None, byte: 49
char: '−', font: FPPTQH+Cambria Math, cid: None, byte: 8722
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: ')', font: FPPTQH+Cambria Math, cid: None, byte: 41
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '×', font: FPPTQH+Cambria Math, cid: None, byte: 215
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: ',', font: FPPTQH+Cambria Math, cid: None, byte: 44
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: ',', font: FPPTQH+Cambria Math, cid: None, byte: 44
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: ' ', font: FPPTQH+Cambria Math, cid: None, byte: 32
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0
char: '\x00', font: FPPTQH+Cambria Math, cid: None, byte: 0


```

```python
for mod in ['pdf2image', 'pypdfium2', 'cairosvg', 'ghostscript']:
    try:
        __import__(mod)
        print(f"{mod}: available")
    except ImportError:
        print(f"{mod}: NOT available")


```

```text
pdf2image: NOT available
pypdfium2: NOT available
cairosvg: NOT available
ghostscript: NOT available


```

```python
import subprocess

for tool in ['pdftoppm', 'pdftotext', 'pdfimages', 'mutool', 'gs']:
    res = subprocess.run(['which', tool], capture_output=True, text=True)
    print(f"{tool}: {res.stdout.strip()}")


```

```text
pdftoppm: /usr/bin/pdftoppm
pdftotext: /usr/bin/pdftotext
pdfimages: /usr/bin/pdfimages
mutool: /usr/bin/mutool
gs: /usr/bin/gs


```

```markdown
# Asian Journal of Research in Computer Science[cite: 1]
**3(2): 1-8, 2019; Article no.AJRCOS.47983**[cite: 1]  
**ISSN: 2581-8260**[cite: 1]

---

## Solving Nurse Scheduling Problem Using Constraint Programming (CP) Technique[cite: 1]

**Oluwaseun M. Alade¹\*, Akeem O. Amusat¹ and Oluyinka T. Adedeji¹**[cite: 1]

¹ Department of Computer Science and Engineering, Faculty of Engineering and Technology, Ladoke Akintola University of Technology, Ogbomoso, Nigeria.[cite: 1]

---

### Authors' contributions[cite: 1]
This work was carried out in collaboration among all Authors[cite: 1]. Author OMA formulated the constraint programming algorithm for solving nurse scheduling problem and wrote the first draft of the manuscript[cite: 1]. Author AOA implemented the formulated algorithm using Python programming language[cite: 1]. Author OTA managed the literature searches, references and does the final manuscript[cite: 1]. All authors read and approved the final manuscript[cite: 1].

### Article Information[cite: 1]
* **DOI:** 10.9734/AJRCOS/2019/v3i230088[cite: 1]
* **Editor(s):**
  * (1) Prof. M. A. Jayaram, Director, Department of Master of Computer Applications, Siddaganga Institute of Technology, Tumakuru, India[cite: 1].
  * (2) Dr. Hasibun Naher, Associate Professor, Department of Mathematics and Natural Sciences, BRAC University, Dhaka, Bangladesh[cite: 1].
* **Reviewers:**
  * (1) Anthony Spiteri Staines, University of Malta, Malta[cite: 1].
  * (2) Pasupuleti Venkata Siva Kumar, Vallurupalli Nageswara Rao Vignana Jyothi Institute of Engineering & Technology, India[cite: 1].
  * (3) Mudasir M. Kirmani, Sher-e-Kashmir University of Agricultural Sciences and Technology of Kashmir, India[cite: 1].
* **Complete Peer review History:** http://www.sdiarticle3.com/review-history/47983[cite: 1]

**Original Research Article**[cite: 1]  
* **Received:** 13 January 2019[cite: 1]  
* **Accepted:** 24 March 2019[cite: 1]  
* **Published:** 12 April 2019[cite: 1]  

---

### ABSTRACT[cite: 1]
Staff scheduling is a universal problem that can be encountered in many organizations, such as call centers, educational institution, industry, hospital, and any other public services[cite: 1]. It is one of the most important aspects of workforce management strategy[cite: 1]. Mostly, it is prone to errors or issues as there are many entities that should be addressed, such as the staff turnover, employee availability, time between rotations, unusual periods of activity, and even the last-minute shift changes[cite: 1]. In this paper, constraint programming (CP) algorithm was developed to solve the nurse scheduling problem[cite: 1]. The developed constraint programming algorithm was then implemented using python programming language[cite: 1]. The developed CP algorithm was experimented with varying number of nurses[cite: 1]. Experimental result confirmed that CP algorithm was able to solve nurse scheduling problem with promising results[cite: 1].

**Keywords:** Constraint satisfaction problem; constraint programming; nurse scheduling problem[cite: 1].

*\*Corresponding author. E-mail: oalade75@lautech.edu.ng, aoamusat@student.lautech.edu.ng, otadedeji@lautech.edu.ng;*[cite: 1]

---

## 1. INTRODUCTION[cite: 1]
Nurse scheduling is nothing but a weekly or monthly plan for all nurses in hospital, and is obtained by assigning shift categories to the nurses or assigning nurses to shift[cite: 1]. Nurse Scheduling represents a task which consists of creating a schedule for the nurses in a hospital[cite: 1]. The Nurse Scheduling Problem (NSP) is a common problem every hospital faces every day[cite: 1].

Constraint Programming (CP) is a relatively modern technology for solving constraint satisfaction and constraint optimization problems[cite: 1]. It has arisen as a combination of techniques mainly coming from the operational research domain, artificial intelligence, and programming languages[cite: 1]. The last 20 years CP has been successfully applied in different application areas, for instance to express geometric coherence in computer graphics, for the conception of complex mechanical structures, to ensure and/or restore data consistency, to locate faults in electrical engineering, and even for DNA sequencing in molecular biology [1][cite: 1].

---

## 2. LITERATURE REVIEW[cite: 1]
Literature on nurse rostering and scheduling is very extensive[cite: 1]. One may refer to literature reviews on the subject that provide in-depth studies on this problem such as [2,3][cite: 1]. A wide variety of methods have been used to tackle nurse scheduling which includes: mathematical programming [4], constraint programming [5], heuristics and meta-heuristics, hybrid methods as well as simulation[cite: 1]. Even creative methods such as auction systems have been applied to tackle nurses' preferences [6][cite: 1].

Abernathy et al. [7] isolated nurse scheduling from the general staffing problem and solved it using mathematical (stochastic) programming techniques[cite: 1]. [8] propose a two-phase goal programming heuristic for the nurse scheduling problem[cite: 1]. [9] describe a software system called "Horoplan" for scheduling nurses in a large hospital[cite: 1]. Apart from rostering, the system also covers some short-term staffing decisions[cite: 1].

Burke et al. [10] hybridize a tabu search approach with algorithms that are based upon human-inspired improvement techniques[cite: 1]. [11] present a mixed-integer quadratic programming formulation to calculate the number of nurses from a certain skill category to do a number of shifts per day[cite: 1]. Three non-overlapping shift types of 8 hours each are used[cite: 1]. The goal function aims at minimizing the difference between a given lower limit for the number of nurses and the variables, which are the number of nurses[cite: 1].

Rosenbloom and Goertzen [12] developed an integer programming algorithm for cyclical scheduling[cite: 1]. The approach consists of 3 stages[cite: 1]. A set of possible schedules is generated in the first stage[cite: 1]. The resulting schedules are evaluated with respect to work regulations and work patterns[cite: 1]. In the second stage, the minimum daily coverage constraints are solved with an integer program[cite: 1]. The third stage converts the solution into work patterns for each nurse[cite: 1]. Even though optimal solutions are generated, the approach only considers work stretches and days off[cite: 1].

Jaumard et al. [13] propose an exact solution approach for a flexible realistic model of the nurse scheduling problem[cite: 1]. The generalized linear programming model applies column generation and branch and bound[cite: 1]. It allows full exploration of the set of feasible solutions[cite: 1]. The authors claim that their model is more flexible to address changes in the scheduling environment than a heuristic model is[cite: 1]. However, in practice, the conflicting nature of the nurse scheduling constraints makes it very difficult to find feasible solutions[cite: 1].

Cheng and Wu [14] developed a nurse rostering system for solving one particular hospital problem[cite: 1]. They make use of the ILOG solver for generating a schedule that satisfies a large set of rules (such as preferred consecutive patterns and shift balance among nurses)[cite: 1]. The rules are divided into hard and soft constraints[cite: 1]. Solutions are generated with a 4-step procedure, that is specifically oriented towards solving the particular problem[cite: 1]. This contribution is less generic because of the problem specific modelling but nonetheless, it has been applied in a real modern hospital and as such is a significant relatively recent addition to the literature[cite: 1].

Smith and Wiggins [15] presents an interactive algorithm which helps the scheduler to construct a cyclical schedule[cite: 1]. The algorithm takes coverage constraints and days off policies into account and it determines the number of personnel members, which is a staffing decision[cite: 1]. Not all the staff members can have rotating schedules, however[cite: 1]. In view of more recent developments in nurse rostering, this early heuristic for cyclical schedules cannot really be considered for practical use today[cite: 1].

Berrada et al. [16] combined tabu search with a multi-objective approach (see also goal programming in the above sections)[cite: 1]. It is interesting that a meta-heuristic is applied instead of an optimization approach but we think that the problem is of relatively low relevance to the real-world situation because it looks only at switching days off and working days for different people[cite: 1].

Dowsland and Aickelin [17] makes use of different neighborhood search strategies in a tabu search algorithm[cite: 1]. The heuristic oscillates between feasible solutions meeting the personnel requirements and schedules concentrating on the nurses' preferences[cite: 1]. At any time of the planning period, the algorithm must provide enough personnel with the requested qualities, while satisfying the people by granting personal requests in a fair manner[cite: 1]. The attractiveness of work patterns differs from person to person[cite: 1]. Rather than designing a generic, widely applicable algorithm, the model was developed for solving the personnel scheduling problem in one particular hospital and produces very good quality results for that data[cite: 1].

Tanomaru [18] presents a genetic algorithm to solve a staff scheduling problem[cite: 1]. The objective is to minimize the total wage cost in a situation where the number of personnel is not fixed[cite: 1]. Solutions have to meet the total workforce requirements while respecting the maximum number of individual working shifts[cite: 1]. Overtime is allowed, however[cite: 1]. Although the problem dimensions are very basic, this is one of the few research papers which allow flexible starting times for the shifts[cite: 1]. Solutions for the personnel are represented by 7 pairs of integers, giving the start and stop times per day[cite: 1]. For real-life problems, Tanomaru concludes that his heuristic mutation operators might be too time consuming[cite: 1]. Also, the number of constraints that are tackled is very low[cite: 1].

Easton and Mansour [19] developed a distributed genetic algorithm for an employee staffing and scheduling problem called 'tour scheduling'[cite: 1]. The algorithm aims at minimizing the number of personnel members to fulfill the demands[cite: 1]. The fitness function represents violations of constraints and individual solutions are improved with local hill climbing operators[cite: 1]. The genetic algorithm works very well for a set of test problems but we think that the model is possibly too simple (e.g. no personal preferences) for real modern applications[cite: 1].

---

## 3. METHODOLOGY[cite: 1]
In this paper, constraint programming technique was used to solve the nurse scheduling problem[cite: 1]. Constraint programming is declarative in nature and does not fix information flow in one direction[cite: 1]. It specifies the properties of the solution to be found and has close affinity with object-oriented paradigm[cite: 1]. The constraint programming algorithm for solving nurse scheduling problem was formulated, implemented using python programming language[cite: 1]. The implemented algorithm was evaluated using runtime and fitness value as performance metrics[cite: 1]. The algorithm was programmed on Windows operating system with a system specification of 8GB memory and CPU of 2.6 GHz[cite: 1].

### 3.1 Formulation of Constraint Programming Algorithm[cite: 1]
In formulating a constraint programming problem, the constraint algorithm tries to find the best solution to the problem[cite: 1]. If no solution or inconsistency is found, then one of the variables with domain size larger than 1 is selected and a new CSP is created for each possible assignment of this variable[cite: 1]. The following are the steps involved in solving a constraint satisfaction problem:[cite: 1]

* **Initial variable assignment:** Each time the solver makes a variable assignment, it has a couple of choices to make in order to select a solution[cite: 1].
* **The solver evaluates the solution for optimality** i.e. fitness value computation[cite: 1].
* **Backtracking:** if the current solution is not optimal, the solver moves back in the search tree to try other variable assignment[cite: 1]. This is called backtracking[cite: 1].
* **Feasible solution:** the solver arrives at the best feasible solution (solution with the best fitness value) when all variable has been assigned[cite: 1].

The pseudocode for the CP algorithm is below:[cite: 1]

```text
Procedure allocate-shift (nurse[], shift-type, shift-num)
Discard nurses who cannot take up shift-type for the week
sort nurse according to the date of last shift-type
i = size(nurse[ ]) - shift-num
if i < 0
    copy the first i nurses in nurse to the end of nurse
endif
i = 0
day = 1
while shift-num > 0
    current-nurse = nurse[i]
    if current-nurse is unavailable for shift-type on day
        swap current-nurse with one in assigned-nurse
        if not successful
            swap current-nurse with nurse[j] (j > i)
        endif
        if not successful
            swap current-nurse with a discarded nurse
        endif
        if not successful
            replace current-nurse with one in assigned-nurse
        endif
        if not successful
            output "No shift can be allocated"
        endif
    endif
    assign shift-type to current-nurse on day
    insert current-nurse into assigned-nurse[]
    increment(i)
    increment(day)
    decrement(shift-num)
endwhile
endprocedure

```

(Source pseudocode notation adapted from text)

There's need to highlight the constraints associated with nurse scheduling problem. Constraints can be classified into two: hard constraints and soft constraints. Hard constraints are those that cannot be violated and define the feasibility of solutions. Hard constraints are concerned with the hospital's needs as opposed to the nurses' preferences. Soft constraints are desirable but not obligatory, and thus can be violated. Table 1 shows various constraints associated with our constraint programming algorithm.

#### Table 1. Constraints and their description



| Constraint | Description |
| --- | --- |
| **HC1** | Each day is divided into three 8-hour shifts (morning, afternoon and evening).

 |
| **HC2** | On each day, all nurses are assigned to different shifts and one nurse has the day off.

 |
| **HC3** | Each nurse works five or six days a week.

 |
| **HC4** | No shift is staffed by more than two different nurses in a week.

 |
| **HC5** | If a nurse works shifts 2 or 3 on a given day, he must also work the same shift either the previous day or the following day.

 |

### 3.2 Mathematical Representation of the Problem



The NSP can be mathematical represented as thus:

$$\max f = \sum_{i=1}^I \sum_{k=1}^K \sum_{s=1}^S (D_{i,k,s}) + (1 - \dots)$$

$$\sum_{i=1}^I \sum_{k=1}^K \sum_{s=1}^S D_{i,k,s}$$

where $i$ represent some nurse $i$.

where $k$ represents the days.

where $s$ represents the shifts.

---

## 4. EXPERIMENTAL RESULTS



The developed algorithm was tested with 14 and 20 nurses using four different shifts (morning, afternoon, night and off). The results for CP algorithm are shown in Table 2 and Table 3 using 14 and 20 nurses respectively. The algorithm was tested under four separate runs.

#### Table 2. Result after 4 runs using 14 nurses



| Run | Runtime of the Program (sec) | Fitness Value |
| --- | --- | --- |
| 1 | 40.75 | 7.87 |
| 2 | 40.92 | 7.87 |
| 3 | 40.72 | 6.93 |
| 4 | 40.73 | 6.12 |
| **Average** | **40.79** | **7.19** |

#### Table 3. Result after 4 runs using 20 nurses



| Run | Runtime of the Program (sec) | Fitness Value |
| --- | --- | --- |
| 1 | 43.90 | 7.87 |
| 2 | 43.87 | 6.71 |
| 3 | 43.97 | 7.01 |
| 4 | 43.92 | 7.21 |
| **Average** | **43.92** | **7.20** |

#### Table 4. Shifts generated by constraint programming algorithm for 14 nurses



(The result showed that all hard constraints are fulfilled and there's no unallocated nurses)

| Nurse/Day | Schedule Sequence (Days 1–29) |
| --- | --- |
| **N1** | GAANAMAOAONNAMM... NNNNAMMOANNONO... AAANMAONMAMNNA... NOAANNMOOAONOO |
| **N2** | 7MNONAMNMNAONAA... NAAAAAOMOOMNNA... OANAANNAOAOOMA... NOMAOAANNOONNA |
| **N3** | ANOONAMMN OOMNMANA NMNOANMOOAMAAM NMOAN... MNAAAMAMA MAOOOAMMNAOMAA MMMANAOANMANMO NOANOOOOOONMM OAOAMAONANONAN OM MAO AMMOMAOMNOOMNO OOOMAAOAAMAMNO NNOAONMAONOMON MAA |
| **N4** | MAOMMOAMANOAOM 4ONANAMNNNOMNNA OMONNANAONNNAM NNNN... 9NNOAAOAOMNONAM... N... AOMONMOONAMMMA NOAOAONOONMAOO NNANANOOMOAMNA OMNOMAOOMNO |
| **N5** | AANAA... OMOOAM AM |
| **N6** | M... MN |
| **N7** | M... MN |
| **N8** | A |
| **N9** | O |
| **N10** | N |
| **N11** | O |
| **N12** | MM... MOMMM... NAMNMNO |
| **N13** | AOOMOOOMMO AMA... MNNOMNANMO |
| **N14** | MOM |

#### Table 5. Shifts generated by constraint programming algorithm for 20 nurses



| Nurse/Day | Schedule Sequence (Days 1–29) |
| --- | --- |
| **N1** | ANOONAMMN... MN NMMMNOOMOA |
| **N2** | OOMNM... NANMAOAMA |
| **N3** | NMOAN... A |
| **N4** | NNNNO... A A |
| **N5** | AANAA |
| **N6** | MOAMN |
| **N7** | MONNM |
| **N8** | *(Allocated shift series)* |
| **N9** | *(Allocated shift series)* |
| **N10** | *(Allocated shift series)* |
| **N11** | *(Allocated shift series)* |
| **N12** | *(Allocated shift series)* |
| **N13** | *(Allocated shift series)* |
| **N14** | *(Allocated shift series)* |
| **N15** | *(Allocated shift series)* |
| **N16** | AANAMAOAONNAMMMNNANM... NNNNAMMOANNONOAANNAN... OANAANNAOAOOMANNMMMA |
| **N17** | NNOAAOAOMNONAMMMAAAO... NAAAAAOMOOMNNAONOOAZ... AAANMAONMAMNNAAAMOZZ |
| **N18** | MNONAMNMNAONAANONAON... MMMANAOANMANMOOMAOON NOANOOOOOONMMONOMON DOOMAAOAAMAMNOAONMMA... NOAANNMOOAONOOAONNAM NOMAOAANNOONNAOAMOOO |
| **N19** | MAOMMOAMANOAOMNOONAA MNOANMOOAMAAMOAANON NANAMNNNOMNNANMANMO ONNANAONNNAMNMMNAN KOOOOOMMONMAOON AONOMAMAANAON... MAONMNNOMNANMOOOMNOA AOOOAMMNAOMAANNOOOM AOAMAONANONANNAONAO MMOMAOMNOOMNOAMNMNN MOOAMMNAMNMNOAMMMMA AMAMAMOMMMAAMMMN... NNOAONMAONOMONAAMAOM NNANANOOMOAMNAONMMNA NOAOAONOONMAOONOMMOA AOMONMOONAMMMAOOAOMN MAAOMNOMAOOMNOAMANMM |
| **N20** | *(Allocated shift series)* |

---

## 5. DISCUSSION



Table 4 shows the shifts generated by constraint programming (CP) algorithm for 14 nurses. Table 5 shows the shifts generated by constraint programming (CP) algorithm for 20 nurses. It is important to know that the CP algorithm was tested 4 times with variable number of nurses. A schedule that produced manually has shown that there is an obviously unbalance shift pattern for the nurses. On the other hand, the schedule produced by CP approaches shown more balance in giving a shift to the nurses where all nurses had assigned to shift morning, afternoon, night and off. This led to fitness value equal to 7.1975. The developed algorithm using the CP approach produce better nurse scheduling due to the minimum fitness value. Although there have nurses which got less weightage but on the next cycle of schedule, the weightage value will be maintained back using swap process.

The CP algorithm developed was able to generate schedules for up to 250 nurses. During experimentation of the algorithm, we found out that the space and time requirement of the algorithm increases as the number of input (i.e. nurses) increase. One interesting feature of the CP algorithm is that, more constraints can be added to improve the quality of the generated solution.

Table 2 and Table 3 shows the result of the algorithm experimentation with 14 nurses and 20 nurses respectively. From Table 2 and Table 3, we can see that the time it took the CP algorithm to generate the schedule for 20 nurses is larger than the time it took it to generate the schedule for 14 nurses.

---

## 6. CONCLUSION



An effective and practical way of generating nurse schedule is vital in order to ensure the effectiveness of the operation in the hospital. In this paper, constraint programming (CP) technique was used to solve nurse scheduling problem (NSP). In regards with the result obtained after various test on different number of nurses, the CP technique shows its ability in finding optimal solution to NSP with higher footprint on computational resources. The CP technique can be summarily described below as:

* CP is a general technique and can encapsulate a lot of work.


* CP allows the use of symbolic representation.


* The performance of the CP algorithm depends on the number input and available computational resources.



---

## 7. FURTHER WORK



After reviewing the performance of CP technique on NSP, the following future studies can be done:

* Add more constraints (e.g. taking the level and experience of nurses into consideration.) to the algorithm.


* Evaluate the performance of CP algorithm with other scheduling algorithms to solve nurse scheduling problem.


* Implement the CP algorithm on GPU (graphics processing unit) to minimize the footprint on system resources and also provide GUI (graphical user interface) for easy use by naive users.



---

### COMPETING INTERESTS



Authors have declared that no competing interests exist.

---

## REFERENCES



1. Rossi F, Beek P, Walsh T. Handbook of Constraint Programming. 2006:32(3):672-695.


2. Burke EK, De Causmaecker P, Vanden Berghe G, Van Landegem H. The state of the art of Nurse Rostering. Journal of Scheduling. 2004:7:441-499.


3. Ernst AT, Jiang H, Krishnamoorthy M, Sier D. Staff scheduling and rostering: A review of applications, methods and models, European Journal of Operational Research. 2004;3-27.


4. Ikegami Niwa A. A Subproblem-centric Model and Approach to the Nurse Scheduling Problem, Mathematical Programming. 2003;97(3):517-541.


5. Weil G, Heus K, Francois P, Poujade M. Constraint programming for nurse scheduling. IEEE Engineering in Medicine and Biology. 1995;417-422.


6. De Grano L. Medeiros DJ, Eitel D. Accommodating Individual preferences in nurse scheduling via Auctions and optimization. Health Care Management Science. 2009;12:228-242.


7. Abernathy WJ, Baloff N, Hershey JC, Wandel S. A three-stage manpower planning and scheduling model: A service-sector example. Operations Research 1973:22:693-711.


8. Arthur JL. Contributions to the Theory and Applications of Goal Programming. Unpublished PhD dissertation, School of Industrial Engineering, Purdue University, West Lafayette.


9. Darmoni SJ, Fajner A, Mahé N, Leforestier A, Vondracek M, Stelian O, Baldenweck Horoplan: Computer-assisted nurse scheduling using constraint based programming. Journal of the Society for Health Systems. 1995;5:41-54.


10. Burke EK, Bykov Y, Petrovic S. A multicriteria approach to examination timetabling, Burke EK, Erben W. (Eds.): Practice and theory of automated timetabling, Third International Conference, Konstanz, Springer. 2000;118-131.


11. Warner DM, Prawda J. A mathematical programming model for scheduling nursing personnel in a hospital. Journal of Management Science. 1972:19:4:411-422.


12. Rosenbloom ES, Goertzen NF. Cyclic nurse scheduling. European Journal of Operational Research. 1987;31(1):19-23.


13. Jaumard Brigitte, Semet Frederic and Tsevi Vovor. A generalized linear programming model for nurse scheduling. European Journal of Operational Research. 1998;107(1):1-18.


14. Cheng BMW, Wu JCK. Nursing staff rostering using ILOG solver. Final year project report, Department of Computer Science and Engineering, The Chinese University of Hong Kong; 1996.


15. Smith ID, Wiggins A. A computer-based nurse scheduling system, computers and Operations Research. 1977;4(3):195-212.


16. Berrada J, Ferland P. Michelon: A Multi-Objective Approach to Nurse Scheduling with both Hard and Soft Constraints, Socio-Economic Planning Science. 1996: 183-193.


17. Dowsland K, Aickelin U: Exploiting problem structure in a genetic algorithm approach to a nurse rostering problem, Journal of Scheduling. 2000;3:139-153.


18. Tanomaru Julio. Staff scheduling by a genetic algorithm with heuristic operators. Conference: Systems, Man and Cybernetics, 1995. Intelligent Systems for the 21st Century., IEEE International Conference. 1995;3:456-461.


19. Easton FF, Mansour N. A distributed genetic algorithm for deterministic and stochastic labor scheduling problems. European Journal of Operational Research. 1999;118(3):505-523.



---

© 2019 Alade et al.; This is an Open Access article distributed under the terms of the Creative Commons Attribution License (http://creativecommons.org/licenses/by/4.0), which permits unrestricted use, distribution, and reproduction in any medium, provided the original work is properly cited.

**Peer-review history:**

The peer review history for this paper can be accessed here: http://www.sdiarticle3.com/review-history/47983

```

```