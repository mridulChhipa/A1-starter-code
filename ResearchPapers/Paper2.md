# A Constraint Satisfaction Problem (CSP) Approach for the Nurse Scheduling Problem

**2022 IEEE Symposium Series on Computational Intelligence (SSCI)**  
**DOI:** [10.1109/SSCI51031.2022.10022250](https://doi.org/10.1109/SSCI51031.2022.10022250)  
**ISBN:** 978-1-6654-8768-9/22/\$31.00 ©2022 IEEE  

**Aymen Ben Said**  
Department of Computer Science, University of Regina, Regina, Canada  
aymenbensaid@uregina.ca  

**Malek Mouhoub**  
Department of Computer Science, University of Regina, Regina, Canada  
mouhoubm@uregina.ca  

---

### Abstract
The Nurse Scheduling Problem (NSP) is a well-known NP-hard combinatorial optimization problem. Solving the NSP involves assigning feasible shift patterns to nurses, satisfying hard constraints while optimizing objectives such as penalty costs. Various approaches have been proposed to tackle the NSP, explicitly using exact or approximate methods, or implicitly using machine learning models. Exact techniques, e.g., Mixed-Integer Linear Programming (MILP), are often time-consuming while approximation methods such as metaheuristics trade running time for the quality of the solution returned. In this paper, we propose an exact alternative method to model and solve the NSP using the Constraint Satisfaction Problem (CSP) framework. More precisely, we use the Weighted Constraint Satisfaction Problem (WCSP) to capture all the constraints related to working requirements, in addition to the quantified nurses' preferences (represented as weights) over shift patterns. Solving the WCSP (corresponding to a given NSP instance) consists of finding an optimal solution satisfying all the constraints while optimizing the objective function (total weight). To solve the WCSP, we have adopted a variant of the Branch & Bound (B&B) algorithm, enhanced with constraint propagation and variables/values ordering heuristics. To assess the time efficiency of this new B&B variant, we conducted an experimental study on several NSP instances. The results show that our algorithm is able to return optimal schedules in acceptable running times.

**Index Terms**—Nurse Scheduling Problem, Combinatorial Optimization, Constraint Satisfaction Problem, Soft Constraints

---

## I. INTRODUCTION

The Nurse Scheduling Problem (NSP) is a challenging combinatorial optimization application where the goal is to assign a set of nurses to shift patterns satisfying hospital requirements (hard constraints) and maximizing nurses' preferences (objective function) [1]–[4]. Although various approaches have been proposed to solve the NSP, to the best of our knowledge, tackling this problem using the Constraint Satisfaction Problem (CSP) framework remains underrepresented in the literature. CSPs are fundamental for solving a large variety of real-world combinatorial problems effectively [5], [6], it forms a simple framework to model and solve. A CSP is usually defined with a set of variables $X = \{x_1, \dots, x_n\}$, defined on a set of non-empty domains of possible values $D = \{dom(x_1), \dots, dom(x_n)\}$, and a set of constraints $C = \{c_1, \dots, c_k\}$ restricting variables' assignment combinations. Solving a given CSP is the process of finding a consistent assignment of domain values to variables, such that all constraints are satisfied. Among the popular algorithms used to solve CSPs is the standard backtracking. Given that the latter suffers from its exponential time cost ($O(d^n)$, where $d$ is the domain size and $n$ the number of variables), constraint propagation techniques and variables ordering heuristics are adopted to reduce this limitation in practice. For many real-world applications under constraints, such as scheduling, planning, and timetabling, the standard CSP might not be practical as the main goal is to look for the best solution satisfying all constraints while optimizing some objectives. This has motivated the research community to develop extensions of CSPs, such as the Weighted Constraint Satisfaction Problems (WCSP) [7], [8], taking into account penalties and costs. More formally, the WCSP includes hard constraints that must be satisfied (like in a typical CSP), and soft constraints that can be violated with associated costs. Solving a WCSP consists of finding an optimal solution satisfying all hard constraints while optimizing the total cost (weight) related to soft constraints.

In this context, we propose an alternative approach to model the NSP problem using the WCSP, and adopt the Branch & Bound (B&B) algorithm as the solving method. To overcome the inherited exponential time cost of B&B ($O(d^n)$, as in the standard backtracking) in practice, we rely on constraint propagation techniques and variables/values ordering heuristics. To assess the efficacy of these techniques when used during the search, we conducted an experiment to study on several NSP instances. The results are promising as they demonstrate that our algorithm is able to return optimal schedules in acceptable running times.

---

## II. LITERATURE REVIEW

Numerous approaches have been proposed to solve the NSP [9]–[12]. In this section, we focus on exact and approximate solving methodologies. In [13], we proposed implicit learning and solving methods based on Machine Learning algorithms: Association Rules Mining (ARM), High Utility Item-set Mining (HUIM), Naive Bayes (NB), and Bayesian Network (BN). The proposed methods were evaluated, and the results were reported in terms of closeness to the input data using the Frobenius Norm. Although the solutions may be generated instantly, they do not guarantee optimality since the constraints and preferences are learned implicitly and embedded in the data's learned patterns. Tassopoulos et al. [14] proposed a meta-heuristic method using a two-phase Variable Neighborhood Search (VNS) algorithm to solve the NSP. Computational experimentation of the latter showed remarkable results in maximizing the objective function compared with different INRC-2010 competition instances. Kumar M. et al. [15] proposed a spreadsheet plug-in tool named SynthCSP merging both the learning and solving tasks of the NSP into a single model, relying on sub-tools COUNT-OR [16], and TaCLe [17]. The latter are capable of learning different types of constraints. SynthCSP works by explicitly learning constraints from input tables, then uses the learned constraints to fill out partially completed schedules in spreadsheets automatically. The limitation in SynthCSP is the capability of completing partially filled schedules using the learned constraints without considering the nurses' preferences that may be estimated from the input tables. Yilmaz et al. [18] implemented a mathematical programming model that aims to minimize nurses' idle wait time during a week planning period, using a set of predefined constraints. This model was evaluated using the integer optimization solver LINGO8.0 to ensure a globally optimal solution. The evaluation showed promising results. The limitation of the above-discussed approximate methods based on machine learning and meta-heuristics is regarding the introduction of some degree of uncertainty without guaranteeing the optimality of the generated solution. Contrarily, the exact methods based on mathematical programming guarantee the optimality of the returned solution but may come with a time complexity trade-off. We propose an alternative exact solving method using the WCSP paradigm to overcome these limitations. Furthermore, we consider local domain consistency and variables ordering heuristics techniques to address the time complexity challenge.

---

## III. NURSE SCHEDULING PROBLEM FORMULATION

To provide a mathematical and theoretical contribution to our proposed approach, we present an NSP problem formulation, using both MILP and WCSP models, respectively.

### A. MILP Formulation

#### Parameters and Indices
- $n =$ Number of nurses
- $m =$ Number of possible shift patterns
- $p_{ij} =$ Preference cost of nurse $i$ working shift pattern $j$
- $h_k =$ Hospital's minimum coverage requirements on day $k$
- $y_i =$ Max number of shifts for nurse $i$ per week
- $i = \{1, \dots, n\}$ is the nurse index
- $j = \{1, \dots, m\}$ is the index of the weekly shift pattern
- $k = \{1, \dots, 7\}$ is the day index
- $s = \{1, \dots, 4\}$ is the shift index within a given day
- $z = \{1, \dots, 28\}$ is the index of shifts in a given shift pattern

#### Decision Variables
$$w_{ij} = \begin{cases} 1 & \text{if nurse } i \text{ is assigned shift pattern } j \\ 0 & \text{Otherwise} \end{cases} \tag{1}$$

$$b_{jz} = \begin{cases} 1 & \text{if shift pattern } j \text{ covers shift } z \\ 0 & \text{Otherwise} \end{cases} \tag{2}$$

#### Constraints
- **$c_1$:** Every nurse must work exactly one feasible shift pattern:
  $$\sum_{j=1}^{m} w_{ij} = 1 \quad \forall i \tag{3}$$

- **$c_2$:** Each schedule must satisfy the hospital's minimum daily shift coverage requirements:
  $$\sum_{i=1}^{n} \sum_{j=1}^{m} \sum_{y=4 \times k - 3}^{4 \times k} w_{ij} b_{jy} \ge h_k \quad \forall k \tag{4}$$

- **$c_3$:** Each nurse may work a maximum of two shifts in a single day:
  $$\sum_{j=1}^{m} \sum_{y=4 \times k - 3}^{4 \times k} w_{ij} b_{jy} \le 2 \quad \forall i, \forall k \tag{5}$$

- **$c_4$:** No nurse may work a night shift followed immediately by a morning shift:
  $$\sum_{j=1}^{m} (w_{ij} b_{j, 4 \times k} + w_{ij} b_{j, 4 \times k + 1}) \le 1 \quad \forall i, \forall k \le 6 \tag{6}$$

- **$c_5$:** Each nurse may not exceed the maximum number of shifts per week:
  $$\sum_{j=1}^{m} \sum_{z=1}^{28} w_{ij} b_{jz} \le y_i \quad \forall i \tag{7}$$

#### Optimization Function
Maximizing the total preference weight for all nurses:
$$\text{Maximize} \left( \sum_{i=1}^{n} \sum_{j=1}^{m} p_{ij} w_{ij} \right) \tag{8}$$

---

### B. WCSP Formulation

The following WCSP description is listed for an NSP problem instance following the above MILP formulation.

To introduce fairness among nurses, we consider a uniform domain for all the nurses that initially contain all the possible combinations of feasible shift patterns ($2^{28}$). Therefore, constraint $c_1$ is not included in the following formulation as it is implicitly handled.

More formally, we define the WCSP as a tuple $(X, D, C, K)$ where $X$, $D$, and $C$ are variables, domains and constraints (defined as listed below). $K$ is the largest numerical value for $p_{ij}$.

- **Variables:** $X = \{X_1, \dots, X_n\}$ corresponds to the set of nurses.
- **Domain:** $D =$ the set of shift patterns.
- **Constraints:** $C = \{c_2, \dots, c_5\}$

Note that constraint $c_1$ is implicitly handled by our CSP representation given that the domain contains all possible shift patterns. Constraint $c_2$ is a global constraint involving all variables while constraints $c_3$, $c_4$, $c_5$ are unary constraints.

In addition, we use a function $A(i, j, k, s)$ that returns $1$ iff Nurse $i$ is assigned shift pattern $j$, and $j$ covers shift $s$ on day $k$, or $0$ otherwise:

$$A(i, j, k, s) = \begin{cases} 1 & \text{if nurse } i \text{ } (X_i) \text{ is assigned shift pattern } j, \text{ and } j \text{ covers shift } s \text{ on day } k \\ 0 & \text{Otherwise} \end{cases}$$

#### Global Constraint
$$c_2: \sum_{i=1}^{n} A(i, j_i, k, s) \ge h_k \quad \forall k, s, \; a_{j_i} \in D \tag{9}$$

#### Unary Constraints
$$c_3: \sum_{s=1}^{4} A(X_i, j_i, k, s) \le 2 \quad \forall X_i, \forall k, \; a_{j_i} \in D \tag{10}$$

$$c_4: A(X_i, j_i, k, 4) + A(X_i, j_i, k+1, 1) \le 1 \quad \forall X_i, \forall k = \{1, \dots, 6\}, \; a_{j_i} \in D \tag{11}$$

$$c_5: \sum_{k=1}^{7} \sum_{s=1}^{4} A(X_i, j_i, k, s) \le y_i \quad \forall X_i, \; a_{j_i} \in D \tag{12}$$

#### Soft Constraints
$$f_i: a_{j_i} \in D \rightarrow p_{ij} \tag{13}$$

#### Optimization Function
$$\text{Maximize} \left( \sum_{i=1}^{n} p_{i j_i} \right) \quad a_{j_i} \in D \tag{14}$$

*(Figure 1 depicts the graph representation of a WCSP representing an NSP with four nurses with their respective domains, and the global and unary constraints according to our WCSP formulation.)*

---

## IV. PROPOSED SOLVING METHOD

After formalizing the NSP as a WCSP (as shown in the previous section), we apply B&B augmented with constraint propagation and variables ordering heuristics. Constraint propagation is based on local consistency techniques [19], [20]. The latter allows to remove some "locally" inconsistent values which will reduce the size of the search space. Variables ordering heuristics help getting the optimal solution sooner following the "fail first principle". The idea here is to order variables such that the next one to be assigned is the one that is most likely leading to a dead-end [21], [22]. Domain values are prioritized according to their respective weights.

### A. Branch & Bound

B&B uses the Depth First Search (DFS) strategy to explore all candidate solutions. The latter is conducted by generating sub-branches following the concept of pruning using the Lower Bound (LB) and Upper Bound (UB) parameters. This pruning will prevent exploring some branches that do not lead to an optimal solution. Given that we are dealing with a maximization problem (maximizing the overall nurses' preferences), UB, also known as optimistic bound, is an overestimation of the best solution. LB indicates the best most recent solution found during the search, and it is updated anytime a consistent solution is found with a higher objective value. As discussed in [23]–[25], we initially set UB according to the most significant predictable weighted solution. Then, we keep updating it respectively according to the weight of the current sub-problem plus the maximum shift patterns' weights that can possibly be assigned to the remaining nurses (the maximum weight is obtained from the preference matrix $p_{ij}$). The UB estimate would help in the pruning process since at any point during the search, if the computed UB estimate for a sub-solution becomes less or equal to LB, then there will be no need to continue exploring the recent decision because we know that even with the maximum weights assigned to the remaining nurses (using the estimated UB), the solution will not be better than the one we already have. This can be seen as a form of Forward Checking to prevent future failure which may significantly reduce the search space, and consequently shorten the running time. The pseudo-algorithm of our Branch and Bound variant is presented in Algorithm 1.

```
Algorithm 1: The Branch & Bound Pseudo-Algorithm
1:  Variables = {1, ..., n}
2:  Domain = {1, ..., m}
3:  OptSol = {∅}
4:  TmpSol = {∅}
5:  UB = ∞
6:  LB = ∅
7:  Branch&Bound(TmpSol, UB, Domain)
8:      if length(TmpSol) = length(Variables)
9:          if UB >= LB and GlobalConst(TmpSol)
10:             LB = UB
11:             OptSol = {∅}
12:             for x in TmpSol
13:                 OptSol.Add(x)
14:             return True
15:     if UB <= LB
16:         return True
17:     for value in Domain
18:         TmpSol.Add(value)
19:         UB = ComputeUB(TmpSol)
20:         Branch&Bound(TmpSol, UB, Domain)
21:         TmpSol.Remove(value)
22: return OptSol, LB
```

To visualize the execution of the adopted B&B algorithm, the B&B solving tree is provided in Figure 2. Every stage of the tree corresponds to a random variable $X_i$ where the tree depth denotes the total number of variables. The nodes are the values assigned to each variable in that stage, and the width represents the domain size. As mentioned above, since B&B uses the Depth First Search approach to enumerate all candidate solutions, we rely on a recursive search procedure that consists of traversing all the tree nodes to search for solutions. An optimal solution is represented by the set of nodes in a given path going from the root node further to the depth node, such that the combination of values assigned to the variables is consistent with all the constraints maximizing the objective function.

### B. Constraint Propagation

Constraint propagation [19] consists in reducing variables domains by removing "locally" inconsistent values. This process is conducted via a local consistency algorithm and can result in two different outcomes. The first possible outcome is ending up with an empty domain which will prove the inconsistency of the WCSP. The second possibility is landing with more than one value in some domains. In this situation, performing B&B is required to solve the problem and return the optimal solution. Many techniques were proposed for local consistency, such as; Arc Consistency, Path Consistency, etc. According to the scope of the constraints of our WCSP (unary and global constraints), we consider two local consistency algorithms; Node Consistency (NC) and Generalized Arc Consistency (GAC).

#### 1) Node Consistency (NC)
Node consistency is considered one of the simplest local consistency algorithms, and it is applied through unary constraints to reduce variables' domain size. This is done by simply eliminating all the values that violate the related unary constraint. In other words, a single variable is node consistent if every value in its domain satisfies the related unary constraint(s). A WCSP is node consistent if all its variables are node consistent [26].

#### 2) Generalized Arc Consistency (GAC)
Given that our WCSP includes a global constraint ($c_2$), we apply a GAC algorithm (the GAC pseudo-algorithm is given in Algorithm 2). GAC is an extension of Arc Consistency (AC), and it is considered the best consistency technique for solving Constraint Satisfaction Problems when paired with a backtrack search.

Different GAC algorithms were proposed to deal with $k$-ary constraints [27], [28]. Enforcing GAC on a non-binary constraint requires that for each value $a$ in the domain of a variable $X_i$ (within the scope of $c$) to have a supporting combination of consistent values in the domains for the remaining variables in the scope of $c$ such that constraint $c$ is satisfied. Thus, all the values of $X_i$'s domain that do not lead to at least one feasible combination of values in the remaining variables, should be eliminated. A WCSP is considered generalized arc consistent if every value in every variable's domain can be paired with at least one combination of values in the rest of the variables in the scope of the stated global constraint.

```
Algorithm 2: The Generalised Arc Consistency Pseudo-Algorithm
1:  Variables = {1, ..., n}
2:  Domain = {1, ..., m}
3:  OptDomain = {∅}
4:  TmpSol = {∅}
5:  GlobalConst = {c2}
6:  GAC(var, TmpSol)
7:      if var > length(Variables)
8:          if GlobalConst(TmpSol)
9:              return True
10:         else
11:             return False
12:     for value in Domain(var)
13:         TmpSol.Add(value)
14:         consistent = GAC(var + 1, TmpSol)
15:         TmpSol.Remove(value)
16:         if var = 0
17:             if consistent = True
18:                 OptDomain.Add(value)
19:         else
20:             if consistent = True
21:                 return True
22: return False
```

---

## V. EXPERIMENTATION

To evaluate the time performance of our B&B algorithm in practice, and the related effect of constraint propagation, we have conducted a series of experiments on randomly generated NSP instances. For simplicity, we consider a common minimum coverage requirement for all the settings and a problem size of 5 Nurses, 5 Days, and 4 Shifts/Day, which initially generates $2^{20}$ possible shift patterns. We then randomly select 100 to 1500 shift patterns. The experiments were conducted on a personal computer with the following specifications: Intel® Core™ i7-10510U CPU @ 1.80GHz – 2.30 GHz and 16.0 GB RAM. The parameters and indices of the NSP instances are listed below. Table I depicts the $p_{ij}$ matrix showing the aversion of a given nurse $i$ to a shift pattern $j$.

### Parameters and Indices
- $n = 5$, $m = 20$
- $h_t = 4$ ($1 \le t \le 5$)
- $y_p = 7$ ($1 \le p \le 5$)
- $i = \{1, \dots, 5\}$
- $j = \{1, \dots, 20\}$
- $k = \{1, \dots, 5\}$
- $s = \{1, \dots, 4\}$
- $z = \{1, \dots, 20\}$

### TABLE I: NSP Instance Example
*(5 Nurses, 5 Days, 4 Shifts/Day, 20 Shift Patterns)*

| Shift Patterns | Nurse 1 | Nurse 2 | Nurse 3 | Nurse 4 | Nurse 5 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| `00110001000011000101` | 7 | 5 | 9 | 2 | 10 |
| `00100000001001001010` | 3 | 5 | 7 | 3 | 5 |
| `01100110010010000001` | 4 | 3 | 4 | 3 | 1 |
| `00110000000011000001` | 5 | 9 | 4 | 8 | 3 |
| `00100100000000101000` | 6 | 8 | 1 | 1 | 10 |
| `00100011000000010010` | 4 | 2 | 7 | 8 | 1 |
| `01000000100000101100` | 5 | 4 | 3 | 1 | 9 |
| `10100100100100000010` | 5 | 3 | 7 | 5 | 10 |
| `00000000000001100101` | 5 | 6 | 9 | 6 | 7 |
| `10000100000010110011` | 3 | 0 | 10 | 10 | 4 |
| `00100100000000100110` | 7 | 3 | 2 | 4 | 4 |
| `00101100000000101100` | 10 | 1 | 2 | 8 | 3 |
| `01001000000101101001` | 1 | 7 | 7 | 8 | 10 |
| `00010010101010000001` | 2 | 5 | 9 | 1 | 4 |
| `10000100000001101010` | 2 | 5 | 10 | 1 | 10 |
| `00010001001100010011` | 2 | 10 | 2 | 4 | 8 |
| `11000001000000101000` | 9 | 7 | 9 | 3 | 4 |
| `00010000001010000001` | 6 | 3 | 9 | 6 | 6 |
| `01010101000010000011` | 8 | 7 | 5 | 3 | 4 |
| `00010000001010100000` | 1 | 4 | 6 | 7 | 2 |

---

### TABLE II: Experiment Results of Our Proposed Method

| Initial Domain | Running Time (s) | Consistent Domain (NC & GAC) | Running Time (s) |
| :---: | :---: | :---: | :---: |
| 100 | 1,767 | 12 | 2 |
| 250 | 2,348 | 22 | 5 |
| 400 | 2,227 | 31 | 2 |
| 500 | 1,342 | 34 | 3 |
| 600 | 821 | 37 | 14 |
| 750 | 616 | 47 | 9 |
| 900 | 5,580 | 52 | 2 |
| 1,000 | 4,936 | 60 | 67 |
| 1,250 | 9,360 | 76 | 38 |
| 1,500 | 20,819 | 97 | 153 |

The results of the experiments are reported in Table II and visualized in Figure 3. First, it is obvious to see the correlation between the domain size of the variables and the Branch & Bound exponential time cost, $O(d^n)$, where $n$ is the number of variables and $d$ their domain size. This is noticeable, especially in the case where Branch & Bound is used without constraint propagation. The effect of constraint propagation is obvious. The last two columns of Table II respectively show the reduced domains (due to constraint propagation) and the related effect on the running time. In the case where the domain size is 1500, the new domain size is reduced to 10%, while 99% of the running time is saved. To highlight the relevance of our proposed constraint propagation techniques as a pre-processing step before search, we conducted additional experiments where we apply Node Consistency using the initially generated shift patterns ($2^{20}$). This pre-processing shows a drastic decrease in the domain size, resulting in removing 990,767 (94%) inconsistent shift patterns, leaving a domain size of 57,809 consistent shift patterns. Although our results may show lower execution time in some of the larger domains compared to other smaller ones, this is justified by the fact that the optimal solution is found at an early stage during search which may result in optimizing the search space by pruning the non-optimal and infeasible solutions with larger costs. Even though the running time may depend on the problem size (number of nurses and domain size), the sooner the optimal solution is found, the lower running time will occur. The latter is exactly our purpose of proposing the values ordering heuristics strategy, where the aim is to prioritize the exploration of shift patterns with higher weights which will maximize our objective, and in case the optimal solution is found early, the sub-branches with lower weights will be pruned.

To investigate on how does Branch & Bound algorithm scales up when the number of nurses increases, we conducted a second set of experiments where the initial domain corresponds to 100 Shift Patterns while the consistent domain is reduced to 47 Shift Patterns, after applying Node Consistency and GAC. The results are reported in Figure 4. As we can see, there are considerable improvements in both the optimized domains and the running time.

---

## VI. CONCLUSION AND FUTURE WORK

We proposed a methodology based on WCSPs and Branch & Bound for solving the NSP. To overcome the time limitations of Branch & Bound in practice, we apply constraint propagation and variables/values ordering heuristics.

In the near future, We will conduct a rigorous experimental evaluation of our proposed method using real-world NSPs obtained from health care units. We also plan to consider nature-inspired techniques for solving NSPs, modeled as a WCSP [29]–[31]. These approximation techniques are capable of providing a good trade-off between the running time and the quality of the solution returned. Another future direction is to solve a variant of the NSP considering ordinal preferences of nurses. In this regard, we will rely on the new model we defined to extend WCSPs to conditional qualitative preferences [32]. Finally, we will explore the case of tackling NSPs in a dynamic environment. A typical scenario occurs when schedules need to be re-planned in real time, due to an unexpected change in demand or nurses call in sick. The current COVID-19 pandemic is a good example reflecting these situations. Following on our past work [33], [34], we will design a solving approach that is capable of finding a new schedule, with minimal perturbation (in terms of re-assignments) in a reasonable amount of time.

---

## REFERENCES

1. U. Aickelin and K. A. Dowsland, "An indirect genetic algorithm for a nurse-scheduling problem," *Computers & Operations Research*, vol. 31, no. 5, pp. 761–778, 2004.
2. P. D. Wright, K. M. Bretthauer, and M. J. Côté, "Reexamining the nurse scheduling problem: Staffing ratios and nursing shortages," *Decision Sciences*, vol. 37, no. 1, pp. 39–70, 2006.
3. K. A. Dowsland and J. M. Thompson, "Solving a nurse scheduling problem with knapsacks, networks and tabu search," *Journal of the Operational Research Society*, vol. 51, no. 7, pp. 825–833, 2000.
4. A. Legrain, H. Bouarab, and N. Lahrichi, "The nurse scheduling problem in real-life," *Journal of Medical Systems*, vol. 39, no. 1, pp. 1–11, 2015.
5. W. Korani and M. Mouhoub, "Discrete mother tree optimization and swarm intelligence for constraint satisfaction problems," in *Proceedings of the 14th International Conference on Agents and Artificial Intelligence – Volume 3: ICAART*, INSTICC, SciTePress, 2022, pp. 234–241.
6. K. Ghedira, *Constraint Satisfaction Problems: CSP Formalisms and Techniques*, ser. Computer Engineering and IT Series. London: Hoboken, N.J.: ISTE; Wiley, 2013.
7. M. C. Cooper, S. De Givry, M. Sánchez, T. Schiex, M. Zytnicki, and T. Werner, "Soft arc consistency revisited," *Artificial Intelligence*, vol. 174, no. 7-8, pp. 449–478, 2010.
8. J. H. Lee and K. L. Leung, "Towards efficient consistency enforcement for global constraints in weighted constraint satisfaction," in *Twenty-First International Joint Conference on Artificial Intelligence (IJCAI)*, 2009.
9. B. Maenhout and M. Vanhoucke, "Branching strategies in a branch-and-price approach for a multiple objective nurse scheduling problem," *Journal of Scheduling*, vol. 13, no. 1, pp. 77–93, 2010.
10. S. Abdennadher and H. Schlenker, "Nurse scheduling using constraint logic programming," in *AAAI/IAAI*, 1999, pp. 838–843.
11. B. Jaumard, F. Semet, and T. Vovor, "A generalized linear programming model for nurse scheduling," *European Journal of Operational Research*, vol. 107, no. 1, pp. 1–18, 1998.
12. A. Legrain, J. Omer, and S. Rosat, "A rotation-based branch-and-price approach for the nurse scheduling problem," *Mathematical Programming Computation*, vol. 12, no. 3, pp. 417–450, 2020.
13. A. Ben Said, E. A. Mohammed, and M. Mouhoub, "An implicit learning approach for solving the nurse scheduling problem," in *Neural Information Processing*, T. Mantoro, M. Lee, M. A. Ayu, K. W. Wong, and A. N. Hidayanto, Eds. Cham: Springer International Publishing, 2021, pp. 145–157.
14. I. X. Tassopoulos, I. P. Solos, and G. N. Beligiannis, "A two-phase adaptive variable neighborhood approach for nurse rostering," *Computers & Operations Research*, vol. 60, pp. 150–169, 2015.
15. M. Kumar, S. Kolb, C. Gautrais, and L. De Raedt, "Democratizing constraint satisfaction problems through machine learning," in *AAAI*, 2021, pp. 16057–16059.
16. M. Kumar, S. Teso, P. De Causmaecker, and L. De Raedt, "Automating personnel rostering by learning constraints using tensors," in *2019 IEEE 31st International Conference on Tools with Artificial Intelligence (ICTAI)*, 2019, pp. 697–704.
17. S. Paramonov, S. Kolb, T. Guns, and L. De Raedt, "TaCLe: Learning constraints in tabular data," in *Proceedings of the 2017 ACM on Conference on Information and Knowledge Management (CIKM)*, 2017.
18. E. Yilmaz, "A mathematical programming model for scheduling of nurses labor shifts," *Journal of Medical Systems*, vol. 36, no. 2, pp. 491–496, 2010.
19. R. Dechter and D. Cohen, *Constraint Processing*. Morgan Kaufmann, 2003.
20. M. Mouhoub, "Dynamic path consistency for interval-based temporal reasoning," in *The 21st IASTED International Multi-Conference on Applied Informatics (AI 2003)*, Innsbruck, Austria, M. H. Hamza, Ed. IASTED/ACTA Press, 2003, pp. 393–398.
21. K. W. Yong and M. Mouhoub, "Using conflict and support counts for variable and value ordering in CSPs," *Applied Intelligence*, vol. 48, no. 8, pp. 2487–2500, 2018.
22. M. Mouhoub and B. Jafari, "Heuristic techniques for variable and value ordering in CSPs," in *Proceedings of the 13th Annual Conference on Genetic and Evolutionary Computation (GECCO)*, 2011, pp. 457–464.
23. S. Rocktäschel, *A Branch-and-Bound Algorithm for Multiobjective Mixed-integer Convex Optimization*, 1st ed. Ilmenau, Germany: Springer Spektrum, Wiesbaden, 2020.
24. M. J. Brusco, *Branch-and-Bound Applications in Combinatorial Data Analysis*, 1st ed., ser. Statistics and Computing. Springer, New York, NY, 2005.
25. M. Haouari, J. Chaouachi, and M. Dror, "Solving the generalized minimum spanning tree problem by a branch-and-bound algorithm," *The Journal of the Operational Research Society*, vol. 56, no. 4, pp. 382–389, 2005.
26. J. Larrosa, "Node and arc consistency in weighted CSP," in *Eighteenth National Conference on Artificial Intelligence (AAAI)*. USA: American Association for Artificial Intelligence, 2002, pp. 48–53.
27. C. Bessière and J. Régin, "Arc consistency for general constraint networks: Preliminary results," in *Proceedings of the Fifteenth International Joint Conference on Artificial Intelligence (IJCAI 97)*, Nagoya, Japan, Morgan Kaufmann, 1997, pp. 398–404.
28. J. Régin, "Generalized arc consistency for global cardinality constraint," in *Proceedings of the Thirteenth National Conference on Artificial Intelligence and Eighth Innovative Applications of Artificial Intelligence Conference (AAAI 96 / IAAI 96)*, Portland, Oregon, USA, AAAI Press/The MIT Press, 1996, pp. 209–215.
29. E.-G. Talbi, *Metaheuristics: From Design to Implementation*. John Wiley & Sons, 2009.
30. W. Korani and M. Mouhoub, "Review on Nature-Inspired Algorithms," *SN Operations Research Forum*, vol. 2, no. 3, pp. 1–26, September 2021.
31. M. Bidar and M. Mouhoub, "Solving weighted constraint satisfaction problems using a new self-adaptive discrete firefly algorithm," in *2019 IEEE International Conference on Systems, Man and Cybernetics (SMC 2019)*, Bari, Italy, IEEE, 2019, pp. 2198–2205.
32. H. Alkhiri and M. Mouhoub, "Weighted constrained CP-nets: An extension of constrained CP-nets with weighted constraints," in *2021 IEEE International Conference on Systems, Man, and Cybernetics (SMC 2021)*, Melbourne, Australia, IEEE, 2021, pp. 1685–1690.
33. M. Bidar and M. Mouhoub, "Nature-inspired techniques for dynamic constraint satisfaction problems," *Operations Research Forum*, vol. 3, no. 2, 2022.
34. M. Mouhoub, "Arc consistency for dynamic CSPs," in *International Conference on Knowledge-Based and Intelligent Information and Engineering Systems*, Springer, 2003, pp. 393–400.
35. L. H. Tein and R. Ramli, "Recent advancements of nurse scheduling models and a potential path," in *Proceedings of the 6th IMT-GT Conference on Mathematics, Statistics and its Applications (ICMSA2010)*, Universiti Tunku Abdul Rahman, Kuala Lumpur, Malaysia, 2011, p. 8943.
