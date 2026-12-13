# Plan content: phases, blocks (videos + weekly practice), coverage map and resources.
# Executed by build_plan.py, which provides phase(), block(), proj(), P(), S(), item(), after(), L(), WEEKS.
# block(title, videos, tasks, extra=project_weeks, sec=..., links=..., note=...): one task entry per lecture week.
# proj(...) right after a block fills that block's project weeks (weeks with no videos).

KHAN = 'https://www.khanacademy.org'

# ======================= PHASE 1 · Algebra & foundations (§1) =======================
phase('found', 'Algebra & mathematical foundations', 'Part 1 · Mathematics · §1', 'Foundation',
      'Comfortable with numbers, algebra, functions, logs, sequences, complex numbers, logic, sets and proofs.',
      'Start here even if school maths feels fine: every later formula in ML is built from these pieces. Do the Khan Academy exercises for each topic; watching is not enough.',
      'Foundations')
block('Numbers, algebra, functions, logs, sequences, trig & complex numbers',
      [S('QUGmwPwtbpg'), S('I1u3pM9g9o8'), S('RQ2nYUBVvqI'), S('JeVSmq1Nrpw'), S('5nZEUpZX_P0'),
       S('LwCRRUa8yTU'), S('sULa9Lc4pck'), P('sq_stats', '34')[0],
       S('_cooC3yG_p0'), S('pXo0bG4iAyg'), S('CecgFWTg9pQ'), S('b-7kCymoUpg'), S('5jwXThH6fg4'),
       S('ZffZvSH285c'), S('EnwWxMZVBeg'), S('2zoiW4PdVKo')] + P('welch_pl', '1-14') + [S('v0YEaeIClKY')],
      ["Khan Academy: fractions, ratios, percentages and the properties of numbers — practise each until you get 100%.",
       "Watch College Algebra with a pencil: pause before every worked example and solve it first. This week: equations, inequalities, functions and graphs, transformations, quadratics.",
       ["Finish College Algebra (polynomials, rational, exponential and logarithmic functions).",
        "Solve 20 log problems by first rewriting each one as an exponent (the triangle of power)."],
       ["Write the nth term and the sum of 3 arithmetic and 3 geometric sequences; check the sums on Desmos.",
        "Draw the unit circle from memory with sin and cos at 0, π/6, π/4, π/3, π/2.",
        "Multiply (2+3i)(1−i) by hand and plot both numbers and the result on the complex plane."]],
      sec='§1', links=[L('Khan Academy Algebra 1', f'{KHAN}/math/algebra'), L('Khan Academy Algebra 2', f'{KHAN}/math/algebra2'),
                       L('Khan Academy Precalculus (trig, complex numbers, series)', f'{KHAN}/math/precalculus'),
                       L('Desmos graphing calculator', 'https://www.desmos.com/calculator')])
block('Logic, sets, proofs & discrete mathematics', P('bazett', '1-85'),
      ["Write 10 sets in roster and set-builder notation; compute A × B, A ∪ B, A ∩ B for small sets; decide which of 5 relations are functions. Build truth tables for p → q and ¬(p ∧ q) and check De Morgan's laws.",
       "Write three short proofs: a direct proof (the sum of two even numbers is even), a proof by contrapositive and a disproof by counterexample.",
       "Prove 1 + 2 + … + n = n(n+1)/2 and 2ⁿ > n by induction; prove one set identity by the element method.",
       "Solve 15 counting problems (permutations, combinations, the MISSISSIPPI kind) and 5 Bayes' theorem problems, including the false-positive medical test."],
      sec='§1', links=[L('Book of Proof (free textbook)', 'https://www.people.vcu.edu/~rhammack/BookOfProof/')])

# ======================= PHASE 2 · Python (§6) + tools (§29 Linux, CLI, Bash, Git) =======================
phase('py', 'Python programming & the developer toolkit', 'Part 2 · Programming · §6 (+ Linux, Bash, Git from §29)', 'Foundation',
      'You write clean, tested Python with classes, generators, decorators, type hints and async code; you live in the terminal and Git; you use the scientific Python stack.',
      'Harvard’s CS50P is the spine. The command line, Bash and Git (listed under §29) are moved here because you need them from the first project onward.',
      'Python')
block('Python with Harvard CS50P (+ the advanced features)',
      after(after(after(P('cs50p', '1-11'), 'Lecture 2', [S('W8KRzm-HUcc'), S('ngCos392W4w')]),
                  'Lecture 5', [S('0LPuG825eAk')]),
            'Lecture 9', [S('jTYiNjvnHZY'), S('bD05uGo_sVI'), S('FsAPt_9Bf3U'), S('RwH2UzC2rIo'),
                          S('Kg1Yvry_Ydk'), S('AMdG7IjgSPM'), S('tb8gHvYlCFs'), S('ftmdDlwMwwQ')]),
      ["Install Python and VS Code (or use the free cs50.dev online editor). Do CS50P Problem Set 0.",
       "Do CS50P Problem Sets 1 and 2. Practise list slicing, tuples, sets and dictionaries in the Python shell.",
       ["Do CS50P Problem Sets 3 and 4.", "Write recursive functions for factorial, Fibonacci and flattening a nested list."],
       ["Do CS50P Problem Sets 5 and 6.", "Find a bug in one of your programs by stepping through it with breakpoint()."],
       "Do CS50P Problem Set 7 (regular expressions); test your patterns on regex101.com.",
       "Do CS50P Problem Set 8: classes with __init__, __str__, @property, class methods and inheritance.",
       ["Do CS50P Problem Set 9.", "Write a generator that yields batches from a list, and an iterator class of your own."],
       ["Write a @timer decorator; add type hints to one program and check it with mypy; create a project with uv; download 3 web pages at once with asyncio and httpx.",
        "CS50P final project: a command-line tool of your own with pytest tests."]],
      sec='§6', links=[L('CS50P problem sets', 'https://cs50.harvard.edu/python/'), L('Official Python tutorial', 'https://docs.python.org/3/tutorial/')])
block('The shell, Bash scripting, Git & debugging (MIT Missing Semester)',
      P('missing26', '1,2') + P('missing20', '2') + P('missing26', '4,5'),
      ["Do the exercises for the shell, command-line environment and shell-scripting lectures. Write a Bash script that renames every .txt file in a folder with today's date.",
       "Do the debugging, profiling and Git exercises. Put your CS50P projects in a GitHub repository with a README; practise branch, merge and rebase."],
      sec='§29', links=[L('Missing Semester lecture notes & exercises', 'https://missing.csail.mit.edu/'), L('Pro Git book (free)', 'https://git-scm.com/book/en/v2')])
block('Jupyter, NumPy, Pandas, Matplotlib, Seaborn, SciPy & SymPy',
      [S('HW29067qVWk'), S('QUT1VHiLmmI')] + P('corey_pandas', '1-5,8,9') + P('corey_mpl', '1,2,6,7,10') +
      [S('6GUZXDef2U0'), S('jmX4FOUEfgU'), S('1yBPEPhq54M')],
      ["In Jupyter: create, reshape, slice and broadcast NumPy arrays; replace a Python loop with a vectorised version and time both. Load a CSV with Pandas.",
       "Answer 10 questions about the Titanic dataset (Kaggle) using Pandas indexing, filters and groupby.",
       "Clean a messy dataset (missing values, wrong types, duplicates); draw line, bar and histogram charts.",
       "Make a 2×2 subplot figure and a Seaborn pairplot; minimise a simple function with scipy.optimize.minimize.",
       ["Use scipy.integrate, scipy.stats and scipy.linalg on small examples; differentiate, integrate and solve equations with SymPy.",
        "Mini-project: an exploratory-analysis notebook on a Kaggle dataset, pushed to GitHub."]],
      sec='§6', links=[L('NumPy for absolute beginners', 'https://numpy.org/doc/stable/user/absolute_beginners.html'),
                       L('10 minutes to pandas', 'https://pandas.pydata.org/docs/user_guide/10min.html'),
                       L('Kaggle Learn: Pandas & data visualisation', 'https://www.kaggle.com/learn')])

# ======================= PHASE 3 · Linear algebra (§2) =======================
phase('la', 'Linear algebra', 'Part 1 · Mathematics · §2', 'Foundation',
      'You can compute and explain matrix products, rank, inverses, eigenvectors, projections, SVD and PCA — and see them in NumPy.',
      '3Blue1Brown first for pictures, then Gilbert Strang’s MIT 18.06 for the real course, then SVD/PCA with Steve Brunton. Strang’s problem sets are on MIT OpenCourseWare.',
      'Linear algebra')
block('Linear algebra: 3Blue1Brown, then MIT 18.06 with Gilbert Strang',
      P('ess_la', '1-16') + [S('f5liqUk0ZTw')] + P('strang', '2-11,15-19,22,23,27,29,31,32'),
      ["After each 3Blue1Brown chapter, compute one example by hand and check it in NumPy (np.dot, np.cross, np.linalg.det, np.linalg.inv, np.linalg.eig).",
       "Start the MIT 18.06 problem sets. Implement Gaussian elimination in NumPy and compare with np.linalg.solve.",
       "Do the 18.06 problems on LU and column spaces. Implement LU decomposition without pivoting and check it against scipy.linalg.lu.",
       "Find the rank, null space and complete solution of 3 matrices by hand; check with SymPy's rref().",
       "Project a vector onto a line and onto a plane; verify that the projection matrix satisfies P² = P and Pᵀ = P.",
       "Fit a line to 20 noisy points with the normal equations; implement Gram–Schmidt and compare with np.linalg.qr.",
       "Compute A¹⁰⁰ by diagonalisation; find the largest eigenvalue of a matrix by power iteration.",
       "Test positive-definiteness with eigenvalues and with a Cholesky factorisation; compute the SVD of a 2×2 matrix by hand and check it with NumPy."],
      sec='§2', links=[L('MIT 18.06 on OpenCourseWare (problem sets & exams)', 'https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/'),
                       L('Mathematics for Machine Learning (free book)', 'https://mml-book.github.io/')])
block('SVD & PCA', P('brunton_svd', '1-4,22,24,25') + P('sq_ml', '30-32,34'),
      ["Compress a photo with a truncated SVD at ranks 5, 20 and 50 and plot the error. Implement PCA from scratch (centre, covariance, eigendecomposition) and compare with sklearn's PCA on the Iris dataset."],
      sec='§2')

# ======================= PHASE 4 · Calculus (§3) =======================
phase('calc', 'Calculus & vector calculus', 'Part 1 · Mathematics · §3', 'Foundation',
      'You can differentiate and integrate, compute gradients, Jacobians and Hessians by hand, and approximate derivatives and integrals numerically.',
      '3Blue1Brown builds the intuition, Khan Academy covers multivariable calculus in short steps, and MIT’s Matrix Calculus for ML connects it to neural networks.',
      'Calculus')
block('Calculus: single-variable, multivariable, vector & matrix calculus, numerical methods',
      after(P('ess_calc', '1-12'), 'Limits', [S('kdEQGfeC0SE')]) + [S('b76wePnIBdU')] +
      P('ka_multivar', '1,8,15,16,19-21,23-25,30-32,49,50,55,60,69-71,73,77,78,82,83,85,86') +
      [S('rB83DpBJQsE'), S('0YqjeqLhDDE'), S('9fGaTU1-f-0'), S('Xw6W3Ph3Wzc')],
      ["Khan Academy: limits, continuity and the derivative rules (chain, product, quotient). Differentiate 20 functions by hand and check them with SymPy.",
       "Plot the Taylor polynomials of eˣ, sin x and ln(1+x) at increasing order; do 10 integrals by substitution; compute partial derivatives, gradients and directional derivatives of 5 functions.",
       "Plot contour maps with gradient arrows (matplotlib quiver); apply the multivariable chain rule; compute the Jacobian and Hessian of 3 functions and classify their critical points.",
       "Derive the gradient of ‖Ax − b‖² and of softmax + cross-entropy; check both with finite differences. Implement the trapezoid rule and Simpson's rule and compare their errors."],
      sec='§3', links=[L('Khan Academy Multivariable calculus', f'{KHAN}/math/multivariable-calculus'),
                       L('MIT 18.S096 Matrix Calculus for ML (notes)', 'https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/')])

# ======================= PHASE 5 · Probability & statistics (§4) =======================
phase('prob', 'Probability, statistics & information theory', 'Part 1 · Mathematics · §4', 'Foundation',
      'You can model uncertainty with distributions, compute expectations, test hypotheses, estimate parameters by maximum likelihood, and reason with entropy and KL divergence.',
      'Harvard Stat 110 (Joe Blitzstein) is the gold standard for probability; StatQuest makes the statistics painless. Do the Stat 110 strategic-practice problems (free on stat110.net).',
      'Probability')
block('Probability with Harvard Stat 110', P('stat110', '1-14,19,29') + [S('HZGCoVF3YvM')],
      ["Stat 110 strategic practice and homework 1. Simulate the birthday problem in Python and compare with the exact answer.",
       "Strategic practice on conditioning. Simulate Monty Hall 100,000 times; build a small table that shows Simpson's paradox.",
       "Strategic practice on random variables and expectation. Use indicator variables to find the expected number of people who get their own hat back.",
       "Plot the PMFs and PDFs of the Bernoulli, Binomial, Poisson, Uniform and Normal distributions with scipy.stats; show that Binomial(n, λ/n) approaches Poisson(λ).",
       "Strategic practice on joint distributions. Simulate the central limit theorem: average n uniform samples for n = 1, 2, 5, 30 and plot the histograms."],
      sec='§4', links=[L('Stat 110 strategic practice, homework & free book', 'http://stat110.net')])
block('Statistics & information theory: sampling, testing, intervals, likelihood, Bayes, entropy, KL',
      P('sq_stats', '3,6,7,18,19,25,28,29,46,30,9,10,11,13,14,16,35,54,55,58') + [S('bFZ-0FH5hfs')] +
      P('sq_ml', '7,8') + [S('ErfnhcEV1O8')] + P('nn3b1b', '9'),
      ["Compute mean, variance, standard deviation, covariance and correlation by hand and with NumPy; bootstrap a 95% confidence interval for a median.",
       "Run a t-test and a chi-square test with scipy.stats on a real dataset; derive the maximum-likelihood estimates for a Bernoulli and a Normal by hand.",
       "Do a Beta–Binomial Bayesian update by hand; compute the entropy of a fair coin and a loaded die; compute KL(p‖q) and KL(q‖p) for two distributions to see that KL is not symmetric."],
      sec='§4', links=[L('An Introduction to Statistical Learning (free book)', 'https://www.statlearning.com/')])

# ======================= PHASE 6 · Optimisation & numerical maths (§5) =======================
phase('opt', 'Optimisation & numerical mathematics', 'Part 1 · Mathematics · §5', 'Foundation → intermediate',
      'You can implement gradient descent, SGD, momentum and Adam(W) from scratch, recognise convex problems, solve constrained ones with Lagrange/KKT, and avoid numerical blow-ups.',
      'Short, focused videos on the optimisers every network uses, then Stephen Boyd’s first convex-optimisation lecture and the numerics of floating point. Quantisation maths comes later, in the LLM-inference block, where it is used.',
      'Optimisation')
block('Gradient descent and the optimisers deep learning uses',
      P('sq_nn', '4') + P('sq_ml', '57') + P('dlai_c2', '15-23') + [S('1_nujVNUsto')],
      ["Implement batch gradient descent, SGD, mini-batch SGD, momentum, RMSProp, Adam and AdamW from scratch in NumPy; run them on the Rosenbrock function and plot their paths."],
      sec='§5')
block('Convex & constrained optimisation',
      [S('AM6BY4btj-M'), S('d0CF3d5aEGc')] + P('ka_multivar', '92,93,97,98') + [S('uh1Dk68cfWs'), S('kV1ru-Inzl4')],
      ["Solve 3 constrained problems with Lagrange multipliers by hand and check them with scipy.optimize.minimize (SLSQP). Solve a least-squares problem and a linear programme with CVXPY."],
      sec='§5', links=[L('Boyd & Vandenberghe, Convex Optimization (free book)', 'https://web.stanford.edu/~boyd/cvxbook/'), L('CVXPY', 'https://www.cvxpy.org/')])
block('Numerical stability, floating point & numerical linear algebra',
      [S('PZRI1IfStY0'), S('dQhj5RGtag0'), S('MZ2VM32h37g')] + P('brunton_svd', '15,13,14,40'),
      ["Show why 0.1 + 0.2 ≠ 0.3 in Python; compute softmax naively and with the log-sum-exp trick on [1000, 1001, 1002]; solve an ill-conditioned least-squares problem (check np.linalg.cond) with the normal equations, QR and SVD and compare the errors. A lighter week: use the spare time to finish earlier exercises."],
      sec='§5')

# ======================= PHASE 7 · C and C++ (§7) =======================
phase('cpp', 'C & C++ for performance', 'Part 2 · Programming · §7', 'Intermediate',
      'You can manage memory by hand, write modern C++ (classes, templates, smart pointers, move semantics), use threads, and make code fast with caches and SIMD.',
      'CS50x teaches C and memory; The Cherno teaches modern C++; MIT 6.172 and CppCon talks teach performance. If you did the chip-design plan, CS61C already covered C, caches and SIMD: skim those weeks.',
      'C/C++')
block('C and memory (Harvard CS50x)', P('cs50x', '2,3,5,6'),
      ["CS50x Problem Set 1 in C (Mario and Cash or Credit).",
       "CS50x Problem Set 2 (Readability and Caesar or Substitution).",
       "CS50x Problem Set 4 (Volume, Filter, Recover); run valgrind until it reports no leaks.",
       "CS50x Problem Set 5 (Speller): build a hash table with structs and pointers."],
      sec='§7', links=[L('CS50x problem sets', 'https://cs50.harvard.edu/x/')])
block('Modern C++ (The Cherno)', P('cherno', '5,16,17,18,20,24,26,27,33,38,42,43,44,46,53,54,59,62,74,84,85,89,90'),
      ["Write a C++ Vector2 and Matrix class with constructors, operator overloads, inheritance and const-correctness; replace raw new/delete with std::unique_ptr.",
       "Write a templated dynamic array with move semantics; sum a large vector with several std::threads; benchmark with std::chrono."],
      sec='§7', links=[L('learncpp.com (free C++ tutorial)', 'https://www.learncpp.com/')])
block('Performance: profiling, caches, SIMD, concurrency',
      P('mit6172', '1') + [S('WDIkqP4JbkE')] + P('mit6172', '10') + [S('vIRjSdTCIEU'), S('F6Ipn7gCOsY')],
      ["Reproduce the lecture-1 matrix-multiply speed-ups in C: loop order, -O3, tiling. Profile with perf and measure each version.",
       "Vectorise a dot product with AVX2 intrinsics (or check auto-vectorisation with -fopt-info-vec); parallelise it with std::thread and OpenMP and plot the speed-up against the thread count."],
      sec='§7', links=[L('MIT 6.172 on OpenCourseWare', 'https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/')])

# ======================= PHASE 8 · CS fundamentals (§8) =======================
phase('cs', 'Computer science fundamentals', 'Part 2 · Programming · §8', 'Intermediate',
      'You can pick and analyse the right data structure and algorithm, and explain how compilers, languages, networks, operating systems, databases and distributed systems work.',
      'MIT 6.006 is the algorithms core; each systems topic uses its best-known free course. Solve problems on LeetCode or NeetCode alongside 6.006.',
      'CS fundamentals')
block('Algorithms & data structures (MIT 6.006)',
      after(after(P('mit6006', '1,2,4,5,7,9,10,12,13,15,16,18,19,23,24,26,27,28'), '2. Data Structures',
                  [S('v4cd1O4zkGw'), S('njTh_OwMljA'), S('wjI1WNcIntg')]),
            '8. Binary Heaps', [S('t0Cq6tVNRBA'), S('zIjfhVPRZCg')]),
      ["Implement a dynamic array, linked list, stack and queue in Python. NeetCode 150: the first 5 ‘Arrays & Hashing’ problems.",
       "Implement merge sort, quicksort, binary search and counting sort; time them on 10⁶ integers. NeetCode: 5 hashing problems.",
       "Implement a binary search tree (insert, delete, traversals) and a binary heap. NeetCode: 5 tree problems.",
       "Implement a trie, and BFS and DFS on a grid. NeetCode: 5 graph problems.",
       "Implement Dijkstra with heapq and Bellman–Ford; test them on random graphs against networkx.",
       "Solve 6 dynamic-programming problems: climbing stairs, coin change, longest common subsequence, edit distance, 0/1 knapsack, longest increasing subsequence.",
       "NeetCode: 5 more DP problems. Write one page on P, NP and NP-complete with an example of each."],
      sec='§8', links=[L('MIT 6.006 on OpenCourseWare (problem sets)', 'https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/'),
                       L('NeetCode roadmap', 'https://neetcode.io/roadmap')])
block('Compilers & programming-language theory',
      P('aiken', '1-3,7,20,21,30,53-56,74,81,96-98,106') +
      P('cs3110', '2,3,46,50,154,155,163,165,167,172,173,176,180,181,184,189,190,196,198'),
      ["Write a tokenizer and a recursive-descent parser for arithmetic expressions in Python that builds an AST.",
       "Turn the parser into an interpreter with variables and constant folding; rewrite 3 loops with map, filter and functools.reduce."],
      sec='§8', note='The Alex Aiken compiler lectures are a fan upload of Stanford’s free compilers course; Cornell CS 3110 covers functional programming and interpreters.',
      links=[L('Crafting Interpreters (free book)', 'https://craftinginterpreters.com/')])
block('Computer networks (Kurose)', P('kurose', '1,2,4,6,7,10,11,12,14,15,18,19,20,21,23,24,26,28,31,32'),
      ["Run curl -v, dig and traceroute against a few websites and explain each line; inspect HTTP and HTTPS requests in your browser's developer tools.",
       "Write a TCP echo server and client with Python sockets, then a UDP version; capture the TCP three-way handshake in Wireshark."],
      sec='§8', links=[L('Kurose & Ross resources and Wireshark labs', 'https://gaia.cs.umass.edu/kurose_ross/')])
block('Operating systems (UC Berkeley CS162)', P('cs162', '1,2,3,6,14,15'),
      ["Write a C program that forks, execs and waits for a child process; read your process's entries under /proc.",
       "Create a race condition with two threads incrementing a counter, then fix it with a mutex; write a producer–consumer queue with a condition variable.",
       "Translate a virtual address through a two-level page table by hand; measure a program's page faults with /usr/bin/time -v."],
      sec='§8', links=[L('Operating Systems: Three Easy Pieces (free book)', 'https://pages.cs.wisc.edu/~remzi/OSTEP/')])
block('Databases (CMU 15-445)', P('cmu15445', '2,3,9,10'),
      ["Write 20 SQL queries with joins, GROUP BY and window functions in SQLite or PostgreSQL (the CMU 15-445 SQL homework is ideal).",
       "Insert keys into an order-3 B+tree by hand; build a vector index with FAISS or pgvector and compare exact and approximate search."],
      sec='§8', links=[L('CMU 15-445 course site (homework & projects)', 'https://15445.courses.cs.cmu.edu/')])
block('Distributed systems (Martin Kleppmann)', P('kleppmann', '1-21'),
      ["Read Kleppmann's lecture notes, sections 1–3; implement Lamport clocks for 3 simulated processes in Python.",
       "Step through the Raft visualisation; write a quorum read/write simulator with 5 replicas and test what happens when 2 fail."],
      sec='§8', links=[L('Kleppmann’s distributed-systems notes (PDF)', 'https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf'),
                       L('Raft visualisation', 'https://raft.github.io/')])

# ======================= PHASE 9 · Classical ML (§10–12, §14) =======================
phase('ml', 'Classical machine learning', 'Part 3 · Classical ML · §10, §11, §12, §14', 'Intermediate',
      'Four finished projects: house-price prediction, a spam classifier, customer segmentation and fraud/anomaly detection, tracked with MLflow or W&B.',
      'Andrew Ng for the first models, StatQuest for every algorithm, Stanford CS229 for the maths, Data School for scikit-learn.',
      'Classical ML')
block('What ML is; linear & logistic regression (Andrew Ng)',
      P('mlspec', '1-41') + [S('QptI-vDle8Y')] + P('sq_stats', '36,42'),
      ["Implement linear regression with gradient descent in NumPy (cost function, gradient, learning-rate plot); do the Course 1 optional labs.",
       "Implement multiple and polynomial regression with feature scaling, then regularised logistic regression from scratch; compare with scikit-learn."],
      sec='§10–11', note='Andrew Ng’s Machine Learning Specialization lessons are on YouTube with generic titles; this plan labels each one. The notebooks are free if you audit the course on Coursera.',
      links=[L('Machine Learning Specialization (audit free)', 'https://www.coursera.org/specializations/machine-learning-introduction')])
block('Data, features, validation, metrics & tuning',
      P('datasch', '2-5') + P('dlai_c2', '1-5') + P('caltech', '8') + P('sq_ml', '1-4,6,23,25-28') +
      [S('wcFdmQSX6hM'), S('6as06vtXNL8'), S('NGq8wnH5VSo')] + P('cs229', '8') + [S('-8s9KuNo5SA')] + P('datasch', '9,8') + [S('t-INgABWULw')],
      ["Train KNN and logistic regression on the Iris dataset with scikit-learn and a train/validation/test split.",
       "Plot training and validation error as model complexity grows to see bias and variance; compute a confusion matrix, precision, recall, F1 and ROC-AUC by hand and with sklearn.metrics.",
       "Build a scikit-learn Pipeline with a ColumnTransformer (imputation, scaling, one-hot encoding) and Ridge, Lasso and Elastic Net; see which coefficients Lasso sets to zero. Find one data leak in a notebook and fix it.",
       "Tune a model with GridSearchCV and then with Optuna, using stratified k-fold cross-validation."],
      sec='§10', links=[L('scikit-learn user guide', 'https://scikit-learn.org/stable/user_guide.html'), L('Optuna', 'https://optuna.org/')])
block('Supervised learning: NB, KNN, trees, forests, boosting, SVM',
      P('sq_ml', '44,45,43,46-50,52,53,58-62,64-68,69,70,72-75') + P('cs229', '10') +
      [S('vV12dGe_Fho'), S('0YRg9DVl0AI'), S('NBg7YirBTN8'), S('uQQa3wQgG_s'), S('yF6nCOGcCuA')],
      ["Train Naive Bayes, KNN, a decision tree and a random forest on the same dataset; draw the tree with sklearn.tree.plot_tree.",
       "Implement gradient boosting for regression from scratch with small scikit-learn trees; compare it with GradientBoostingRegressor.",
       "Train XGBoost, LightGBM and CatBoost on one tabular dataset and compare accuracy and training time.",
       "Train SVMs with linear, polynomial and RBF kernels on make_moons; plot the decision boundaries for several C and gamma values.",
       "Forecast a time series with lag features, XGBoost and TimeSeriesSplit; explain a model with SHAP values, partial-dependence plots and permutation importance."],
      extra=3, sec='§11', links=[L('Kaggle: House Prices competition', 'https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques'),
                                 L('UCI SMS Spam Collection', 'https://archive.ics.uci.edu/dataset/228/sms+spam+collection')])
proj(["Project 1 — house-price prediction (week 1 of 2): Kaggle ‘House Prices’. Explore the data, handle missing values, engineer features, and set a cross-validated linear-regression baseline."],
     ["Project 1 — house-price prediction (week 2 of 2): try Ridge, Lasso, a random forest and XGBoost/LightGBM; tune with Optuna; explain the final model with SHAP; submit to Kaggle and write a README with your results."],
     ["Project 2 — spam classifier: UCI SMS Spam Collection. Bag-of-words or TF-IDF features (scikit-learn’s CountVectorizer/TfidfVectorizer) with Naive Bayes and logistic regression; report precision, recall and a confusion matrix; wrap the model in a small command-line or Streamlit app."])
block('Unsupervised learning, anomaly detection & association rules',
      P('sq_ml', '41,40,42') + [S('qMTuMa86NzU')] + P('cs229', '14') + P('sq_ml', '39') + [S('eN0wFzBA4Sc'),
      S('UqqPm-Q4aMo'), S('Y1x51i1936M'), S('T3Pd_3QP9J4')],
      ["Cluster one dataset with k-means (choose k with the elbow and silhouette), hierarchical clustering, DBSCAN and a Gaussian mixture; visualise the clusters with PCA and t-SNE.",
       "Implement Andrew Ng's Gaussian anomaly detector and compare it with IsolationForest; reduce the same data with UMAP; mine association rules on a groceries dataset with mlxtend's apriori."],
      extra=3, sec='§12', note='Andrew Ng’s anomaly-detection lecture is a re-upload of his Stanford machine-learning course.',
      links=[L('UCI Online Retail dataset', 'https://archive.ics.uci.edu/dataset/352/online+retail'),
             L('Kaggle: Credit Card Fraud Detection', 'https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud')])
proj(["Project 3 — customer segmentation: UCI ‘Online Retail’. Build RFM features (recency, frequency, monetary value), cluster with k-means and a Gaussian mixture, describe each segment and suggest one action for each."],
     ["Project 4 — fraud/anomaly detection (week 1 of 2): Kaggle ‘Credit Card Fraud Detection’. Baselines: IsolationForest, a Gaussian anomaly model and class-weighted logistic regression. Measure precision–recall AUC, not accuracy."],
     ["Project 4 — fraud/anomaly detection (week 2 of 2): XGBoost with class weights or SMOTE; tune the decision threshold for a target recall; write up how much fraud you catch against how many false alarms."])
block('ML tools: MLflow, Weights & Biases, DVC',
      P('mlopszoom', '8-13') + [S('tHAFujRhZLA'), S('kLKBcPonMYw')],
      ["Re-run your house-price project with MLflow tracking and the model registry; log the same runs to Weights & Biases; version the dataset with DVC."],
      sec='§14', links=[L('MLflow docs', 'https://mlflow.org/docs/latest/index.html'), L('Weights & Biases docs', 'https://docs.wandb.ai/'), L('DVC docs', 'https://dvc.org/doc')])

# ======================= PHASE 10 · Deep learning (§15–17) =======================
phase('dl', 'Deep learning', 'Part 4 · Deep learning · §15, §16, §17', 'Intermediate → advanced',
      'Networks you trained yourself in PyTorch: an MLP, a CNN image classifier, an RNN/LSTM, a VAE and a GNN — plus the same model in Keras and JAX and exported to ONNX.',
      'Karpathy’s micrograd shows you backprop from scratch; Andrew Ng explains each training trick; Stanford CS231N covers CNNs. Use Google Colab or Kaggle for a free GPU.',
      'Deep learning')
block('Neural networks from first principles',
      P('mit6s191', '1') + P('nn3b1b', '1-4') + P('dlai_c1', '25-42') + P('z2h', '1'),
      ["Write out the forward and backward pass of a 2-layer network for one example by hand; do MIT 6.S191 lab 1.",
       "Implement a 2-layer network in NumPy (Andrew Ng's planar-data exercise): forward pass, backprop, gradient check.",
       "Build micrograd alongside Karpathy, then train it on make_moons; add ReLU and a second optimiser."],
      sec='§15', links=[L('MIT 6.S191 labs', 'https://introtodeeplearning.com/'), L('Neural Networks: Zero to Hero', 'https://karpathy.ai/zero-to-hero.html')])
block('PyTorch & training deep networks well',
      P('pt_beg', '1-6') + P('sq_nn', '10,12') + P('dlai_c2', '6-14,27-30'),
      ["Rewrite your NumPy network in PyTorch; train an MLP on Fashion-MNIST with a DataLoader and log it to TensorBoard.",
       "Add dropout, weight decay, input normalisation, He initialisation, batch norm and a learning-rate schedule one at a time, and compare the training curves."],
      sec='§15, §17', links=[L('PyTorch tutorials', 'https://pytorch.org/tutorials/'), L('Dive into Deep Learning (free book)', 'https://d2l.ai/')])
block('Architectures: CNNs, RNNs, LSTMs, GRUs',
      P('dlai_c4', '1-11,14,15') + P('cs231n25', '5,6') + P('dlai_c4', '20,21') + P('sq_nn', '15,16') + [S('hkJNjxlEO-s')] + P('cs231n25', '7'),
      ["Implement a 2-D convolution in NumPy and check it against torch.nn.functional.conv2d; add a residual connection to a small CNN and train it on CIFAR-10.",
       "Do the CNN part of CS231n assignment 2; load a pretrained ResNet from torchvision and inspect its layers.",
       "Fine-tune a pretrained ResNet on a small image dataset with data augmentation; train a character-level LSTM and a GRU on a text file."],
      extra=1, sec='§16', links=[L('CS231n assignments & notes', 'https://cs231n.github.io/')])
proj(["Project — CNN image classifier: fine-tune a pretrained ResNet or EfficientNet on a dataset you choose (for example a Food-101 subset) with augmentation; show learning curves and a confusion matrix, and publish a Gradio demo on Hugging Face Spaces."])
block('Autoencoders, VAEs, GANs & graph neural networks',
      [S('hZ4a4NgM3u0'), S('9zKuYvjFFS8'), S('8L11aMN5KY8')] + P('cs224w', '17,19,21,22'),
      ["Train an autoencoder and a VAE on MNIST and plot the latent space; train a small GAN; train a GCN on the Cora dataset with PyTorch Geometric."],
      sec='§16', links=[L('PyTorch Geometric', 'https://pytorch-geometric.readthedocs.io/')])
block('TensorFlow/Keras, JAX & ONNX', [S('JDaMpwCiiJU'), S('SstuvS-tVc0'), S('IDc3SzRbkxM'), S('Wp5PaRpudlk')],
      ["Rebuild your Fashion-MNIST MLP in Keras 3 and in JAX (jax.grad with optax); export the PyTorch model to ONNX, run it with onnxruntime and compare outputs and speed."],
      sec='§17', links=[L('Keras getting started', 'https://keras.io/getting_started/'), L('JAX docs', 'https://jax.readthedocs.io/'), L('ONNX Runtime docs', 'https://onnxruntime.ai/docs/')])

# ======================= PHASE 11 · Reinforcement learning (§13) =======================
phase('rl', 'Reinforcement learning', 'Part 3 · Classical ML · §13', 'Advanced',
      'An RL agent you built: tabular Q-learning, then DQN and PPO on Gymnasium environments, with learning curves.',
      'Placed after deep learning so DQN, policy gradients and PPO make sense. David Silver’s DeepMind course is the classic; Pieter Abbeel adds the deep-RL algorithms.',
      'RL')
block('Reinforcement learning (David Silver, Pieter Abbeel)',
      P('silver', '1-7') + P('abbeel', '2-6') + [S('2sp_eucoX2I'), S('qgb0gyrpiGk')] + P('agentic25', '7'),
      ["Describe the agent, environment, states, actions, rewards and policy for 3 everyday tasks; compute discounted returns for a short reward sequence.",
       "Write the Bellman equations for a small MDP; implement policy evaluation, policy iteration and value iteration on Gymnasium FrozenLake.",
       "Implement Monte Carlo and TD(0) prediction, then SARSA on CliffWalking.",
       "Implement tabular Q-learning on Taxi-v3, then Q-learning with a linear value-function approximator on CartPole.",
       "Implement REINFORCE on CartPole in PyTorch, then DQN with a replay buffer and a target network.",
       "Train PPO (actor-critic) and SAC with Stable-Baselines3 on LunarLander and Pendulum and compare learning curves; read the Spinning Up ‘Key concepts’ page."],
      extra=2, sec='§13', links=[L('Sutton & Barto (free book)', 'http://incompleteideas.net/book/the-book-2nd.html'),
                                 L('Spinning Up in Deep RL', 'https://spinningup.openai.com/'), L('Gymnasium', 'https://gymnasium.farama.org/'),
                                 L('CleanRL single-file implementations', 'https://docs.cleanrl.dev/')])
proj(["Project 5 — RL agent (week 1 of 2): implement DQN from scratch for Gymnasium LunarLander; log returns and tune the replay buffer, ε-schedule and target-network updates."],
     ["Project 5 — RL agent (week 2 of 2): implement PPO from scratch (use CleanRL's single-file PPO as a reference) on the same environment; compare it with your DQN and with Stable-Baselines3; record a video of the trained agent."])

# ======================= PHASE 12 · NLP (§18) =======================
phase('nlp', 'Natural language processing', 'Part 5 · LLMs · §18', 'Advanced',
      'Classic NLP pipelines (tokenise, TF-IDF, NER) and neural language models (word2vec, makemore, a seq2seq translator); the fine-tuned sentiment classifier follows in the first Transformer weeks.',
      'codebasics for practical classic NLP, Stanford CS224N for the theory, Karpathy’s makemore for building language models by hand.',
      'NLP')
block('From text processing to neural language models',
      P('cb_nlp', '6,8,10,12,15,18') + [S('4AjieiJ1CXo')] +
      P('cs224n', '1,2') + P('sq_nn', '17') + [S('9S0-OC4LFNo')] + P('cb_nlp', '24') + P('z2h', '2,3,4') + P('cs224n', '5,6'),
      ["With spaCy, tokenise, lemmatise and extract named entities from 20 news articles; build a bag-of-words text classifier.",
       "Classify news headlines with TF-IDF and logistic regression; write a rule-based relation extractor (‘X founded Y’) with spaCy's Matcher.",
       "Train word2vec with gensim on a corpus and explore analogies and nearest neighbours; train a fastText classifier.",
       "Build the bigram and MLP language models with Karpathy and generate new names.",
       "Finish makemore part 2, then do part 3: plot activation and gradient statistics and add batch norm.",
       "Do CS224N assignment 3 or 4; build a seq2seq translator with attention (the PyTorch ‘NLP from scratch’ tutorial)."],
      sec='§18', links=[L('CS224N course site (assignments)', 'https://web.stanford.edu/class/cs224n/'),
                        L('Jurafsky & Martin, Speech and Language Processing (free)', 'https://web.stanford.edu/~jurafsky/slp3/'),
                        L('spaCy free course', 'https://course.spacy.io/')])

# ======================= PHASE 13 · Transformers & LLMs (§19–23) =======================
phase('llm', 'Transformers & large language models', 'Part 5 · LLMs · §19–§23', 'Advanced',
      'A GPT you trained from scratch with your own tokenizer, a LoRA/QLoRA fine-tune aligned with DPO, and a quantised model served fast — and you can explain Llama, Qwen, Gemma and Mistral.',
      'This is the heart of the plan. Karpathy (build it), Stanford CS336 (how real labs do it), Umar Jamil (paper-level detail).',
      'LLMs')
block('The Transformer architecture',
      P('nn3b1b', '5,6,7') + P('sq_nn', '19,20') + P('cs224n', '8') + [S('bCz4OMemCcA'), S('1biZfFLPRSY'), S('o29P0Kpobz0'), S('G45TuC6zRf4')] +
      P('nn3b1b', '8') + P('z2h', '7') + P('sq_nn', '21,22') + [S('90mGPxR2GgY'), S('GSt00_-0ncQ'), S('1RN88O9C13U')],
      ["Draw a transformer block from memory (embeddings, attention, MLP, residuals, layer norm); compute scaled dot-product attention for 3 tokens by hand and in NumPy.",
       "Implement multi-head attention with a causal mask, sinusoidal positional encodings and RoPE in PyTorch; print the tensor shapes at every step.",
       "Build nanoGPT on Tiny Shakespeare alongside Karpathy; train it on Colab and sample from it with different context windows.",
       "Fine-tune a BERT model for sentiment analysis with the Hugging Face Trainer on IMDB and compare it with your TF-IDF baseline; run an extractive question-answering pipeline."],
      sec='§19 (+ §18)', links=[L('The Illustrated Transformer', 'https://jalammar.github.io/illustrated-transformer/'),
                                L('nanoGPT', 'https://github.com/karpathy/nanoGPT'), L('Hugging Face LLM course', 'https://huggingface.co/learn/llm-course')])
block('LLM architecture, tokenisers, pretraining, data, scaling & evaluation',
      [S('7xTGNNLPyMI')] + P('z2h', '9') + P('cs336_25', '1,2,3') + P('cs224n', '9') + P('cs336_25', '9,13') +
      [S('vB9pHTZKoGQ')] + P('z2h', '10') + P('cs336_25', '12') + [S('8Q_tqwpTpVU')],
      ["Write a one-page summary of how an LLM is made: data → tokens → pretraining → post-training → inference.",
       "Build the BPE tokenizer with Karpathy (minbpe); train it on your own text and compare with tiktoken and a SentencePiece model.",
       "Start CS336 assignment 1: the BPE tokenizer. Count the FLOPs and memory of a small transformer by hand.",
       "Continue CS336 assignment 1: implement RMSNorm, SwiGLU, RoPE and the transformer LM. Compare causal (GPT) and masked (BERT) language-model objectives in a paragraph.",
       "Fit a scaling law to the final loss of 3–4 small model sizes you train; filter and deduplicate a small web-text sample with MinHash.",
       "Start reproducing GPT-2 (124M) with Karpathy (build-nanogpt).",
       "Finish the GPT-2 reproduction with mixed precision, torch.compile and flash attention; train on a FineWeb-Edu shard and save checkpoints.",
       "Evaluate your model with lm-evaluation-harness (HellaSwag) and held-out perplexity; check a benchmark for contamination with n-gram overlap; write one paragraph on how state-space models differ from attention."],
      extra=1, sec='§20', links=[L('Stanford CS336 assignments', 'https://stanford-cs336.github.io/'), L('minbpe', 'https://github.com/karpathy/minbpe'),
                                 L('build-nanogpt', 'https://github.com/karpathy/build-nanogpt'),
                                 L('FineWeb write-up', 'https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1'),
                                 L('lm-evaluation-harness', 'https://github.com/EleutherAI/lm-evaluation-harness')])
proj(["Project — your own GPT: train a 10–50M-parameter GPT with your own BPE tokenizer on a corpus you choose; report loss curves, samples and HellaSwag or perplexity; publish the code and a model card on Hugging Face."])
block('Fine-tuning & alignment: SFT, PEFT, LoRA/QLoRA, RLHF, DPO, GRPO',
      P('cs224n', '11') + P('anlp24', '6') + [S('HcVtpLAGMXo'), S('yu27PWzJI_Y'), S('PXWYUTMt-AU'), S('fQirE9N5q_Y')] +
      P('sq_nn', '25') + P('cs336_25', '15') + [S('hvGa5Mba4c8')] + P('cs336_25', '16') + [S('xT4jxQUl0X8'), S('nNHBb_2hMWI')] +
      P('cs224n', '16') + [S('3rlYBCDK0K4')] + P('hfcourse', '59'),
      ["Run full supervised fine-tuning of a small model (for example SmolLM2 or Qwen3-0.6B) on an instruction dataset with TRL's SFTTrainer.",
       "Implement a LoRA layer from scratch on one linear layer; then fine-tune with Hugging Face PEFT using LoRA and QLoRA (4-bit) and compare GPU memory; try prompt tuning.",
       "Derive the DPO loss from the RLHF objective on paper; train with TRL's DPOTrainer on a preference dataset.",
       "Train a small model with GRPO on GSM8K using TRL; build a 50-prompt eval set and score the base and tuned models with an LLM judge."],
      extra=2, sec='§21', links=[L('TRL docs', 'https://huggingface.co/docs/trl'), L('PEFT docs', 'https://huggingface.co/docs/peft'),
                                 L('Unsloth (fast QLoRA on free GPUs)', 'https://docs.unsloth.ai/')])
proj(["Project — fine-tune & align (week 1 of 2): pick a domain (your notes, a support FAQ, a subject you know), build an SFT dataset and fine-tune a 1–8B open model with QLoRA on Colab or Kaggle."],
     ["Project — fine-tune & align (week 2 of 2): collect preference pairs and run DPO; evaluate base vs SFT vs DPO on your eval set; merge the adapter and publish the model with a model card."])
block('Inference & optimisation: quantisation, KV cache, FlashAttention, batching, MoE',
      [S('pAJHTxBxK4Y'), S('0VdNflU08yA')] + P('effml26', '16,15') + [S('80bIUggRJf4'), S('o68RRGxAtDo'), S('gMOAud7hZg4'), S('5ZlavKF_98U'),
      S('yjvMtJNecec'), S('S-8yr_RibJ4')] + P('cs336_25', '10') + P('effml26', '8') + [S('9tvJ_GYJA-o'), S('sOPDGQjFcuM')] +
      P('cs336_25', '4'),
      ["Quantise a weight matrix to INT8 with absmax and zero-point schemes in PyTorch and measure the error; load a model in FP16, BF16, 8-bit and 4-bit and compare memory and output quality.",
       "Add a KV cache to your nanoGPT and measure tokens per second with and without it; implement top-k and top-p sampling and speculative decoding with a small draft model.",
       "Serve a model with vLLM and with llama.cpp (GGUF); benchmark latency and throughput at several batch sizes and context lengths.",
       "Implement a top-2 mixture-of-experts layer with a load-balancing loss; quantise a model with AWQ or GPTQ and compare quality."],
      sec='§22', links=[L('vLLM docs', 'https://docs.vllm.ai/'), L('llama.cpp', 'https://github.com/ggml-org/llama.cpp'),
                        L('MIT 6.5940 EfficientML (slides & labs)', 'https://efficientml.ai/')])
block('Modern model families: Llama, Qwen, Gemma, Mistral, DeepSeek, reasoning & small models',
      P('cme295', '2') + [S('Mn_9W1nCFLo')] + P('cs25', '29') + [S('47IVqXuYYzI'), S('Qwfsj-oM_CE'), S('FagNt06rSBk'), S('0VLAoVGf_74'),
      S('xCRvOUykOX0')] + P('cs25', '37') + [S('-TiET_K-E_g'), S('t-53fouKqWI')],
      ["Read the Llama 3 paper's architecture section and list every change from GPT-2 (RMSNorm, SwiGLU, RoPE, grouped-query attention).",
       "Load the configs of Llama, Qwen3, Gemma 3 and Mistral/Mixtral from Hugging Face and fill a comparison table: layers, heads, KV heads, context length, vocabulary, MoE, attention type.",
       "Run a small reasoning model locally with Ollama and compare thinking vs direct answers on 10 maths questions; run a 1–3B model on a laptop or phone and measure tokens per second; extract structured data from text with LangExtract."],
      sec='§23', links=[L('Llama 3 paper', 'https://arxiv.org/abs/2407.21783'), L('Qwen3 technical report', 'https://arxiv.org/abs/2505.09388'),
                        L('Gemma 3 technical report', 'https://arxiv.org/abs/2503.19786'), L('Mixtral paper', 'https://arxiv.org/abs/2401.04088'),
                        L('DeepSeek-R1 paper', 'https://arxiv.org/abs/2501.12948'), L('Ollama', 'https://ollama.com/')])

# ======================= PHASE 14 · Generative & multimodal AI (§24–25) =======================
phase('gen', 'Generative & multimodal AI', 'Part 6 · Generative AI · §24, §25', 'Advanced',
      'A diffusion model you trained (flow matching on images), a CLIP-style retrieval demo, and a speech pipeline (Whisper ASR + TTS).',
      'Stanford CS236 and MIT 6.S184 (2026) for the theory of generative models; CS231N, CS25 and specialist talks for vision, audio and video.',
      'GenAI & multimodal')
block('Generative modelling: densities, VAEs, GANs, diffusion & flow matching',
      P('cs236', '1,4,5,9') + P('nn3b1b', '10') + [S('EhndHhIvWWw')] + P('mit6s184_26', '1-4') +
      [S('1CIpzeNxIhU'), S('J87hffSMB60'), S('WgrmCVa35ws')],
      ["Fit a Gaussian mixture by maximum likelihood; train a small autoregressive model on binarised MNIST pixels.",
       "Derive the VAE's ELBO on paper; train a DCGAN on MNIST or CelebA with the PyTorch tutorial.",
       "Implement the DDPM forward noising process and visualise it; train a tiny DDPM on 2-D toy data.",
       "Do the MIT 6.S184 labs on flow and diffusion models: implement flow matching on 2-D data.",
       "Generate images with Stable Diffusion in diffusers; vary the guidance scale, sampler and number of steps; try image-to-image and ControlNet with an edge map."],
      extra=1, sec='§24', links=[L('CS236 notes', 'https://deepgenerativemodels.github.io/'), L('MIT 6.S184 course site & labs', 'https://diffusion.csail.mit.edu/'),
                                 L('diffusers docs', 'https://huggingface.co/docs/diffusers')])
proj(["Project — diffusion / flow matching: train a class-conditional flow-matching (or DDPM) U-Net on Fashion-MNIST or CIFAR-10 with classifier-free guidance; show samples per class and how guidance strength changes them."])
block('Video, audio, music & speech generation; multimodal generation',
      P('cs25', '41,9') + [S('eWAJZfD-aR0'), S('jADIVqTut5E'), S('4Lbox-d0UcE'), S('3jGAU2sbAyY')] + P('cs25', '50'),
      ["Run an open text-to-video model with diffusers on Colab; encode and decode audio with a neural codec (EnCodec) at several bitrates and listen to the difference.",
       "Generate music with MusicGen; synthesise speech with an open TTS model and clone your own voice (only ever your own)."],
      sec='§24', note='The neural-codec video comes from a smaller channel; it was kept because it explains audio tokenisation clearly.')
block('Multimodal AI: vision, OCR, ViT, CLIP, audio, speech, video, VLMs',
      P('dlai_c4', '23-31') + P('cs231n25', '9') + [S('or8AcS6y1xg'), S('j6kuz_NqkG0'), S('KcSXcpluDe4')] + P('cs231n25', '16') + P('cs25', '31') +
      P('audio_ml', '2,10,15,17') + P('mit6s191', '45') + [S('Kh058oMt-08'), S('8nZjiXEdMH0'), S('UX2bXCnFAdI')] + P('cs231n25', '10'),
      ["Run YOLO object detection and SAM segmentation on your own photos; compute IoU and non-max suppression by hand for 3 boxes.",
       "Implement ViT patch embedding in PyTorch; classify images zero-shot with CLIP; caption images and read a scanned page with a vision-language model or Tesseract OCR.",
       "Ask a small vision-language model (for example Qwen2.5-VL or SmolVLM) questions about images; load audio with librosa and compute its Fourier transform.",
       "Compute STFTs and mel spectrograms with librosa; transcribe audio with Whisper and measure the word error rate with jiwer.",
       "Verify two speakers with speaker embeddings (SpeechBrain); classify a short video clip with a pretrained video model such as VideoMAE."],
      extra=1, sec='§25', note='The x-vector speaker-recognition talk comes from a smaller channel; the rest are Stanford, MIT, Google and specialist lectures.',
      links=[L('Hugging Face audio course', 'https://huggingface.co/learn/audio-course'), L('Hugging Face computer-vision course', 'https://huggingface.co/learn/computer-vision-course'),
             L('Ultralytics YOLO docs', 'https://docs.ultralytics.com/')])
proj(["Project — multimodal demo: a voice assistant (Whisper → LLM → TTS) or a CLIP image search over your own photos, with a Gradio interface on Hugging Face Spaces."])

# ======================= PHASE 15 · AI infrastructure (§29–31) =======================
phase('infra', 'AI infrastructure: cloud, distributed training & serving', 'Part 8 · Infrastructure · §29, §30, §31', 'Advanced',
      'A model served behind a FastAPI/vLLM endpoint in Docker on Kubernetes with autoscaling, streaming, caching, rate limits and monitoring — and a multi-GPU training run with DDP/FSDP.',
      'Infrastructure comes before agents so your agent projects can run on your own served models. Linux, Bash and Git from §29 were covered in the Python phase.',
      'Infrastructure')
block('Cloud & infrastructure: virtualisation, Docker, Kubernetes, clouds, storage, databases, APIs',
      [S('FZR0rG3HKIk'), S('LMAEbB2a50M'), S('cjXI-yxqGTI'), S('pg19Z8LL06w'), S('SXwC9fSwct8'), S('s_o8dwzRlu4'), S('lex-DYi1UpU'),
       S('JIbIYCM48to'), S('CTIJWijru9E'), S('Pt9LelJ0fL0'), S('PmxWTTpXNLI'), S('ZfTOQJlLsAs'), S('l1X9_4NsnyI'), S('jgpVdJB2sKQ'),
       S('iYM2zFP3Zn0'), S('-mN3VyJuCjM'), S('hltLrjabkiY')],
      ["Put your house-price model in a FastAPI app with a Dockerfile; add a Postgres service with Docker Compose.",
       "Run a local Kubernetes cluster with kind or minikube; deploy your container with a Deployment and a Service and scale it; upload files to S3 or Google Cloud Storage on a free tier.",
       "Query Postgres from Python; cache responses in Redis; design a REST API for your model with OpenAPI docs and call it over HTTPS."],
      sec='§29', links=[L('Docker get-started guide', 'https://docs.docker.com/get-started/'), L('Kubernetes basics tutorial', 'https://kubernetes.io/docs/tutorials/kubernetes-basics/'),
                        L('kind (local Kubernetes)', 'https://kind.sigs.k8s.io/'), L('AWS free tier', 'https://aws.amazon.com/free/'),
                        L('Google Cloud free tier', 'https://cloud.google.com/free'), L('Azure free account', 'https://azure.microsoft.com/free/')])
block('Distributed training: data, tensor, pipeline & expert parallelism',
      P('cs336_25', '7,8') + [S('69itccnFvjY')] + P('ddp', '1-6') + P('fsdp', '2-11') + [S('By_O0k102PY'), S('hc0u4avAkuM'), S('T22e3fgit-A')] +
      P('cs25', '45') + [S('rfu5FwncZ6s'), S('7Lr8aTILCUk'), S('49DzPT9HFJM'), S('H-slZ-dfAjo')],
      ["Work out by hand the memory per GPU of a 7B model under data, tensor and pipeline parallelism; do the CS336 assignment-2 parts that need no cluster.",
       "Write all-reduce with torch.distributed on CPU (gloo, 4 processes); convert your Fashion-MNIST script to DDP and launch it with torchrun; wrap a model in FSDP.",
       "Train with FSDP or DeepSpeed ZeRO-2/3 on Kaggle's free 2-GPU notebooks and compare memory per GPU; profile the time spent in NCCL communication.",
       "Read the Ultra-Scale Playbook's sections on 5-D parallelism; write a Slurm batch script for a 2-node torchrun job and add checkpoint-and-resume so training survives a crash."],
      extra=1, sec='§30', links=[L('PyTorch DDP tutorial series', 'https://pytorch.org/tutorials/beginner/ddp_series_intro.html'),
                                 L('PyTorch FSDP tutorial', 'https://pytorch.org/tutorials/intermediate/FSDP_tutorial.html'),
                                 L('DeepSpeed', 'https://www.deepspeed.ai/'), L('The Ultra-Scale Playbook', 'https://huggingface.co/spaces/nanotron/ultrascale-playbook')])
proj(["Project — multi-GPU training: train your GPT from the LLM phase with DDP and then FSDP on 2+ GPUs (Kaggle's 2×T4 or a rented cloud node), with checkpointing and resume; report throughput, memory and scaling efficiency."])
block('Model serving: vLLM, TGI, Triton, Ray, Kubernetes, gateways, streaming, monitoring',
      P('fsdl', '12') + [S('pJ_nCklQ65w'), S('Tv71-g75OgU'), S('OuBxnfPA15g'), S('m_iPBW1f780'), S('Dty23tvTUDo'), S('4Rbd_1Kb2qU'), S('TJ5K1CO9Wbs'),
      S('hsJ2qtwoWZw'), S('qSIhO0EDsoA'), S('6ULyxuHKxg8'), S('Nk7qDiLHyuU'), S('LQuuoHTyYz8'), S('dBmxNsS3BGE'), S('dGAgxozNWFE'), S('YXkOdWBwqaA'),
      S('4HlNv1qpZFY'), S('xTTtqwGWemw')] + P('mlopszoom', '21,22') + [S('QJTRNxUxmuc')] + P('fsdl', '15') +
      [S('hMs8VNRy5Ys')] + P('cs25', '49'),
      ["Serve an open model with vLLM's OpenAI-compatible server and with TGI; call both with the OpenAI Python client.",
       "Serve a model with Triton or Ray Serve; deploy with KServe on your local cluster with a Horizontal Pod Autoscaler; put LiteLLM in front as a gateway with API keys and routing.",
       "Add token streaming (server-sent events), a token-bucket rate limiter and a Redis response cache to your FastAPI endpoint; write a batch-scoring job; add drift and latency monitoring.",
       "Tune vLLM for cost: compare throughput and cost per million tokens across batch sizes, quantised weights and GPU types."],
      extra=2, sec='§31', links=[L('vLLM docs', 'https://docs.vllm.ai/'), L('Text Generation Inference docs', 'https://huggingface.co/docs/text-generation-inference'),
                                 L('Ray Serve docs', 'https://docs.ray.io/en/latest/serve/index.html'), L('KServe', 'https://kserve.github.io/website/'),
                                 L('LiteLLM docs', 'https://docs.litellm.ai/'), L('Full Stack Deep Learning', 'https://fullstackdeeplearning.com/course/2022/'),
                                 L('MLOps Zoomcamp', 'https://github.com/DataTalksClub/mlops-zoomcamp')])
proj(["Project — serving stack (week 1 of 2): serve your fine-tuned model with vLLM in Docker on Kubernetes, behind a FastAPI or LiteLLM gateway with streaming, authentication and rate limits."],
     ["Project — serving stack (week 2 of 2): add autoscaling, a Redis cache, logging and Prometheus + Grafana dashboards (latency, tokens per second, GPU use); load-test with Locust; version models in the MLflow registry; write a runbook."])

# ======================= PHASE 16 · AI agents (§26–28) =======================
phase('agents', 'AI agents & autonomous systems', 'Part 7 · Agents · §26, §27, §28', 'Advanced → research',
      'Five agent projects: a personal research assistant, an AI search engine, a coding assistant on an open model, a multi-agent research system and an assistant with user-controlled memory.',
      'The capstone: it uses everything before it. Anthropic, Andrew Ng and the UC Berkeley agent MOOCs give the ideas; the framework videos give the tools.',
      'Agents')
block('Agent foundations: loops, tools, structured output, planning, memory, retrieval, evals, safety',
      P('llmagents', '11') + [S('D7_ipDqhtwk'), S('sal78ACtGTc'), S('h8gMhXYAv1k'), S('gMeTK6zzaO4'), S('yj-wSRJwrrc')] + P('llmagents', '12') +
      P('ragscratch', '1-10,12-15') + P('advagents', '10') + [S('E0k9Ppq6yXY'), S('6t7YJcEFUIY'), S('LP5OCa20Zpg'), S('IsZVCnViwhk'),
      S('FgxwCaL6UTA')] + P('agentic25', '1'),
      ["Write an agent loop from scratch in about 100 lines, with no framework: an LLM that calls a calculator and a web-search tool until it can answer.",
       "Return structured output validated with Pydantic; build a minimal RAG pipeline: chunk, embed, store in Chroma, retrieve, answer with sources.",
       "Add query rewriting, routing and re-ranking to your RAG; add a planning step that splits a task into sub-tasks, and a reflection step that critiques the draft answer.",
       "Give your agent working memory (the conversation) and long-term memory (a vector store); add a human-approval step before risky tool calls and retries with error recovery.",
       "Write an eval suite of 20 tasks (pass/fail checks plus an LLM judge); attack your agent with 5 prompt injections and add defences such as tool allow-lists and least-privilege permissions."],
      extra=2, sec='§26', links=[L('Anthropic: Building effective agents', 'https://www.anthropic.com/engineering/building-effective-agents'),
                                 L('Berkeley LLM Agents MOOC', 'https://llmagents-learning.org/f24'), L('Hugging Face agents course', 'https://huggingface.co/learn/agents-course'),
                                 L('Pydantic docs', 'https://docs.pydantic.dev/'), L('OWASP Top 10 for LLM applications', 'https://genai.owasp.org/llm-top-10/')])
proj(["Project 1 — personal research assistant (week 1 of 2): an agent that searches the web and your own PDFs (RAG), reads the sources and writes a cited summary."],
     ["Project 1 — personal research assistant (week 2 of 2): add a planner that splits a question into sub-questions, memory of past questions, citation checks against the sources and an eval set; ship it as a CLI or Streamlit app."])
block('Frameworks & protocols: Transformers, LangChain, LangGraph, LlamaIndex, MCP, A2A, workflow engines',
      [S('QEaBAZQCtwE'), S('lG7Uxts9SXs'), S('jGg_1h0qzaM'), S('cCyYGYyCka4'), S('CQywdSdi5iA'), S('kQmXtrmQ5Zg'), S('Fbr_Solax1w'),
       S('QmY_7ePR1hM'), S('89WOM-kV7Ws')] + P('llmagents', '10'),
      ["Rebuild your research assistant in LangGraph: a state graph with tool nodes, a checkpointer and a human-in-the-loop interrupt; run a Transformers pipeline locally as one of its tools.",
       "Index a document collection with LlamaIndex and compare its retrieval with your own RAG on 20 questions.",
       "Write an MCP server in Python that exposes two tools (search your notes, run SQL) and connect it to an MCP client or the MCP Inspector; read the A2A spec and write an agent card.",
       "Point your agent at your own vLLM OpenAI-compatible endpoint; run a multi-step workflow with retries in Temporal; try a two-agent conversation with AutoGen."],
      extra=4, sec='§27', links=[L('LangGraph docs', 'https://langchain-ai.github.io/langgraph/'), L('LlamaIndex docs', 'https://docs.llamaindex.ai/'),
                                 L('Model Context Protocol', 'https://modelcontextprotocol.io/'), L('A2A protocol', 'https://github.com/a2aproject/A2A'),
                                 L('Temporal docs', 'https://docs.temporal.io/')])
proj(["Project 2 — AI search & research engine (week 1 of 2): a Perplexity-style app: query → search API → fetch and clean pages → chunk and embed → retrieve → answer with inline citations."],
     ["Project 2 — AI search & research engine (week 2 of 2): add re-ranking, follow-up questions, streamed answers and caching; measure citation accuracy on 30 questions."],
     ["Project 3 — coding assistant on an open model (week 1 of 2): serve an open coding model (for example Qwen2.5-Coder or Devstral) with vLLM; build an agent with read-file, edit-file, run-tests and shell tools inside a Docker sandbox."],
     ["Project 3 — coding assistant on an open model (week 2 of 2): expose the tools over MCP, add a plan → edit → test loop, and evaluate on 10 small bug-fix tasks from your own repositories."])
block('Advanced agents: multi-agent, hierarchical, research, coding, browser & computer use, observability, security',
      [S('B_0TNuYi56w')] + P('agentic25', '3,5') + P('llmagents', '7') + [S('hUCn9ZnXujQ')] + P('advagents', '7') +
      [S('zr_DuUzFEd4'), S('2E8iTvGo9Hs'), S('csT16BaTHwY'), S('iR4Cy-RURbo'), S('mR-WAvEPRwE')],
      ["Build a hierarchical orchestrator–worker system in LangGraph: a planner sends sub-questions to researcher agents in parallel and a writer merges their findings.",
       "Give your coding agent a proper harness (context management, sub-agents, a test-driven stopping rule); automate a simple web task with a browser agent (Playwright or browser-use).",
       "Trace your agents with Langfuse; run tool code in a sandbox (Docker or E2B); turn one task into a long-running job with checkpoints, so it can resume after a crash; try a computer-use agent in a virtual machine."],
      extra=4, sec='§28', links=[L('Berkeley Advanced LLM Agents MOOC', 'https://llmagents-learning.org/sp25'), L('Langfuse docs', 'https://langfuse.com/docs'),
                                 L('E2B sandboxes', 'https://e2b.dev/docs'), L('browser-use', 'https://github.com/browser-use/browser-use'),
                                 L('pgvector', 'https://github.com/pgvector/pgvector')])
proj(["Project 4 — multi-agent research system (week 1 of 2): a planner, parallel researcher agents and a writer–critic pair with shared state and a token budget."],
     ["Project 4 — multi-agent research system (week 2 of 2): add tracing, cost and latency dashboards, and guardrails against prompt injection from web pages; compare quality with a single agent on 20 questions."],
     ["Project 5 — assistant with persistent, user-controlled memory (week 1 of 2): store memories in Postgres + pgvector with a clear schema; the user can view, edit, export and delete every memory."],
     ["Project 5 — assistant with persistent, user-controlled memory (week 2 of 2): add memory extraction and consolidation, retrieval at chat time, a consent prompt before saving anything sensitive, encryption at rest, and tests proving that deleted memories are never recalled."])


# ======================= Coverage map: every topic in §1–§31 → the weeks that teach it =======================
def wk_of(*keys):
    """Weeks containing a video whose id equals a key or whose title contains it (case-insensitive)."""
    out = set()
    for k in keys:
        hit = False
        for w in WEEKS:
            for x in w['v']:
                if x['id'] == k or (len(k) >= 3 and k.lower() in x['t'].lower()):
                    out.add(w['w'])
                    hit = True
        assert hit, ('coverage key matches no video', k)
    return out


def projw(*keys):
    """Project weeks whose task text contains a key."""
    out = set()
    for k in keys:
        hit = {w['w'] for w in WEEKS if w.get('proj') and any(k.lower() in t.lower() for t in w['tasks'])}
        assert hit, ('coverage key matches no project week', k)
        out |= hit
    return out


CHECK = []


def C(sec, title, subtopics, *keys, proj=()):
    CHECK.append(dict(t=f'§{sec} {title}', s=subtopics, w=sorted(wk_of(*keys) | projw(*proj))))


# Part 1 — Mathematics
C(1, 'Numbers & arithmetic', 'Arithmetic and number systems; fractions, ratios and percentages', 'QUGmwPwtbpg', 'Math Antics')
C(1, 'Algebra', 'Exponents and logarithms; algebraic expressions; equations and inequalities; functions and graphs; polynomials', 'LwCRRUa8yTU', 'Triangle of Power', 'VSi0Z04fWj0')
C(1, 'Sequences, series & complex numbers', 'Sequences and series; complex numbers (plus trigonometry and e^iπ)', 'arithmetic sequences', 'Geometric series', 'Imaginary Numbers Are Real', 'v0YEaeIClKY')
C(1, 'Logic, sets & proofs', 'Logic and propositions; set theory; mathematical proof techniques', 'Set-Builder', 'Truth Table', 'Step-By-Step Guide to Proofs', 'Induction')
C(1, 'Discrete mathematics', 'Counting, relations, recursion, graphs, discrete probability', 'Relations and their Inverses', 'MISSISSIPPI', 'Graph Theory')
C(2, 'Vectors, matrices & tensors', 'Scalars; vectors; matrices; tensors; matrix addition and multiplication; dot and cross products', 'fNk_zzaMoSs', 'Matrix multiplication as composition', 'Dot products and duality', 'Cross products', "What's a Tensor")
C(2, 'Linear transformations & spaces', 'Linear transformations; vector spaces; basis and dimension; linear independence; rank', 'Linear transformations and matrices', 'Abstract vector spaces', 'Independence, Basis, and Dimension', 'Four Fundamental Subspaces')
C(2, 'Determinants, inverses & eigenvectors', 'Determinants; inverse matrices; eigenvalues and eigenvectors', 'The determinant', 'Inverse matrices', 'Properties of Determinants', '21. Eigenvalues and Eigenvectors', 'Diagonalization')
C(2, 'Orthogonality, projections, SVD & PCA', 'Orthogonality; projections; singular value decomposition; principal component analysis', 'Orthogonal Vectors', 'Projections onto Subspaces', 'Gram-Schmidt', 'Singular Value Decomposition', 'Principal Component Analysis')
C(3, 'Single-variable calculus', 'Limits; continuity; differentiation; integration; Taylor series', 'The essence of calculus', 'Limits to define continuity', 'Integration and the fundamental theorem', 'Taylor series')
C(3, 'Multivariable calculus', 'Partial derivatives; gradients; directional derivatives; chain rule; Jacobians; Hessians', 'Partial derivatives, introduction', 'Directional derivative', 'Multivariable chain rule', 'The Jacobian matrix', 'The Hessian matrix')
C(3, 'Vector & matrix calculus', 'Gradient fields; vector calculus (divergence, curl); matrix calculus for ML', 'Vector fields, introduction', 'Divergence intuition', 'curl intuition', '0YqjeqLhDDE')
C(3, 'Numerical calculus', 'Numerical differentiation; numerical integration', '9fGaTU1-f-0', 'Xw6W3Ph3Wzc')
C(4, 'Probability theory', 'Probability; conditional probability; Bayes’ theorem', 'Lecture 1: Probability and Counting', 'Lecture 4: Conditional Probability', 'HZGCoVF3YvM')
C(4, 'Random variables & distributions', 'Random variables; distributions; Bernoulli, binomial, Poisson and normal; expected value; variance', 'Random Variables and Their Distributions', 'Expectation, Indicator', 'The Poisson distribution', 'Normal distribution', 'Calculating the Mean, Variance')
C(4, 'Statistics', 'Covariance and correlation; sampling; hypothesis testing; confidence intervals', 'Covariance', "Pearson's Correlation", 'Sampling from a Distribution', 'Hypothesis Testing', 'p-values', 'Confidence Intervals')
C(4, 'Estimation & Bayesian statistics', 'Maximum likelihood estimation; Bayesian statistics', 'Maximum Likelihood, clearly', 'Maximum Likelihood For the Normal', 'Bayesian Statistics')
C(4, 'Information theory', 'Entropy; information theory; mutual information; KL divergence', 'Entropy (for data science)', 'Mutual Information', 'ErfnhcEV1O8', 'Cross-entropy: Compression')
C(5, 'Gradient-based optimisation', 'Gradient descent; SGD; mini-batch; momentum; Adam and AdamW', 'Gradient Descent, Step-by-Step', 'Stochastic Gradient Descent', 'Mini Batch', 'Gradient Descent With Momentum', 'Adam Optimization', '1_nujVNUsto')
C(5, 'Convex & constrained optimisation', 'Convex optimisation; constrained optimisation (Lagrange, KKT)', 'Convexity and The Principle of Duality', 'Lagrange multipliers', 'Karush', 'kV1ru-Inzl4')
C(5, 'Numerics', 'Numerical stability; floating-point arithmetic; numerical linear algebra', 'Floating Point Numbers', 'log-sum-exp', 'Least Squares Regression and the SVD', 'Randomized Singular')
C(5, 'Quantisation mathematics', 'Number formats and quantisation maths (taught where it is used, in LLM inference)', 'Number Formats', '0VdNflU08yA')
# Part 2 — Programming and computer science
C(6, 'Python basics', 'Variables and types; strings and numbers; conditions; loops; functions; recursion', 'Lecture 0 - Functions, Variables', 'Lecture 1 - Conditionals', 'Lecture 2 - Loops', 'Solving Any Recursive')
C(6, 'Python data structures, files & errors', 'Lists, tuples, dictionaries, sets; file handling; exceptions; modules and packages', 'Lists, Tuples, and Sets', 'Lecture 6 - File I/O', 'Lecture 3 - Exceptions', 'Lecture 4 - Libraries')
C(6, 'Object-oriented & advanced Python', 'OOP; classes and inheritance; iterators and generators; decorators; type hints', 'Lecture 8 - Object-Oriented', 'Iterators and Iterables', 'Generators - How', 'Decorators', 'Type Hints')
C(6, 'Python tooling', 'Virtual environments; APIs; asynchronous programming; unit testing; debugging', 'VENV', 'UV - A Faster', 'Python Requests', 'Intro to async Python', 'Lecture 5 - Unit Tests', 'python debugger')
C(6, 'Scientific Python', 'NumPy; Pandas; Matplotlib; SciPy; SymPy; Seaborn; Jupyter', 'Jupyter Notebook Tutorial', 'NumPy Tutorial', 'Pandas Tutorial', 'Matplotlib Tutorial', 'SciPy Tutorial', 'SymPy Tutorial', 'Seaborn Tutorial')
C(7, 'C: memory & pointers', 'Memory management; pointers; structures; memory allocation', 'cwtpLIWylAw', 'F9-yqoS7b8w', '0euvEdPwQnQ')
C(7, 'Modern C++', 'References; classes; object-oriented design; templates; smart pointers; move semantics', 'REFERENCES in C++', 'CLASSES in C++', 'Virtual Functions', 'Templates in C++', 'SMART POINTERS', 'Move Semantics')
C(7, 'Data structures & algorithms in C/C++', 'Data structures; algorithms', 'Lecture 2 - Arrays', '0euvEdPwQnQ', 'std::vector')
C(7, 'Performance & concurrency', 'Concurrency; multithreading; CPU optimisation; profiling; SIMD; cache-aware programming; parallel computing', 'Threads in C++', 'BENCHMARKING', 'Introduction and Matrix Multiplication', 'Measurement and Timing', 'Scott Mey', 'SIMD', 'Back to Basics: Concurrency')
C(8, 'Data structures', 'Arrays; linked lists; stacks and queues; hash tables; trees; BSTs; heaps; graphs', '2. Data Structures and Dynamic Arrays', 'Linked Lists', 'Stacks and Queues', '4. Hashing', 'Binary Trees', 'Binary Heaps', 'Data Structures: Tries')
C(8, 'Algorithms & complexity', 'Sorting; searching; dynamic programming; graph algorithms; time and space complexity; Big-O', 'Big O Notation', 'Sets and Sorting', 'Breadth-First Search', 'Dijkstra', '15. Dynamic Programming', '19. Complexity')
C(8, 'Compilers & programming-language theory', 'Compiler design; programming-language theory', 'Structure of a Compiler', 'Lexical Analysis', 'Introduction to Parsing', 'Register Allocation', 'Functional Programming')
C(8, 'Networks & operating systems', 'Computer networks; operating systems', 'The network edge', 'Transport-layer', 'What is an Operating System', 'Threads and', 'Virtual Memory')
C(8, 'Databases & distributed systems', 'Databases; distributed systems', 'Relational Model', 'Modern SQL', 'B+Trees', '5.1: Replication', 'Consensus', 'Raft')
# Part 3 — Classical ML
C(10, 'What ML is; data & features', 'What ML is; features and labels; datasets; training, validation and testing; preprocessing; feature engineering', 'What is machine learning?', 'Supervised learning, part 1', 'Train/Dev/Test', 'Feature Engineering for ML', 'ColumnTransformer')
C(10, 'Generalisation', 'Model selection; bias and variance; overfitting and underfitting; regularisation; generalisation', 'Bias/Variance', 'Bias-Variance Tradeoff', 'The problem of overfitting', 'Regularization Part 1', 'Elastic Net')
C(10, 'Validation, metrics, tuning & leakage', 'Cross-validation; evaluation metrics; hyperparameter tuning; data leakage', 'Cross Validation', 'Confusion Matrix', 'ROC and AUC', 'Optuna', 'best model parameters', 'fit_transform')
C(10, 'Interpretability', 'Model interpretability (SHAP, partial dependence, permutation importance)', 'Shapley Values', 'Partial Dependence', 'Permutation Feature Importance')
C(11, 'Regression', 'Linear, multiple and polynomial regression; regression', 'Linear regression model, part 1', 'Multiple Regression', 'Polynomial regression', 'R-squared')
C(11, 'Classification', 'Logistic regression; Naive Bayes; k-nearest neighbours; SVMs; classification', 'Logistic regression', 'Naive Bayes', 'K-nearest neighbors', 'Support Vector Machines')
C(11, 'Trees & ensembles', 'Decision trees; random forests; gradient boosting; XGBoost; LightGBM; CatBoost', 'Decision and Classification Trees', 'Random Forests', 'Gradient Boost Part 1', 'XGBoost Part 1', 'CatBoost Part 1', '0YRg9DVl0AI')
C(11, 'Supervised projects', 'Project 1 house-price prediction; Project 2 spam classifier', 'XGBoost in Python', proj=['house-price', 'spam classifier'])
C(12, 'Clustering', 'K-means; hierarchical clustering; DBSCAN; Gaussian mixture models', 'K-means clustering', 'Hierarchical Clustering', 'DBSCAN', 'Gaussian Mixture', proj=['customer segmentation'])
C(12, 'Dimensionality reduction', 'Dimensionality reduction; PCA; t-SNE; UMAP', 'StatQuest: Principal Component Analysis', 'StatQuest: t-SNE', 'UMAP')
C(12, 'Anomalies & association rules', 'Anomaly detection; association-rule learning', 'Anomaly detection', 'Isolation Forests', 'Apriori', proj=['fraud/anomaly'])
C(13, 'RL foundations', 'Agents and environments; states and actions; rewards; policies; value functions; MDPs; Bellman equations', 'Introduction to Reinforcement Learning', 'Markov Decision Process', 'Planning by Dynamic Programming')
C(13, 'Value-based RL', 'Q-learning; deep Q-networks', 'Model Free Control', 'Value Function Approximation', 'Deep Q-Learning')
C(13, 'Policy-based RL', 'Policy gradients; actor-critic methods; PPO', 'Policy Gradient Methods', 'Policy Gradients and Advantage', 'TRPO and PPO', 'DDPG and SAC', proj=['RL agent'])
C(13, 'Model-based & multi-agent RL', 'Model-based RL; multi-agent RL', 'Model-based RL', 'Multi-Agent Reinforcement', 'Noam Brown')
C(14, 'ML tools', 'scikit-learn; XGBoost; LightGBM; Jupyter; MLflow; Weights & Biases; Optuna; DVC', 'scikit-learn', 'XGBoost in Python', 'LightGBM', 'MLflow', 'Weights & Biases', 'Optuna', 'DVC')
# Part 4 — Deep learning
C(15, 'Neurons & layers', 'Artificial neurons; perceptrons; layers; weights and biases', 'But what is a neural network', 'Neural Network Representations', 'Computing Neural Network Output')
C(15, 'Activations & losses', 'Activation functions (sigmoid, tanh, ReLU, leaky ReLU, softmax); loss functions', 'Activation Functions', 'ArgMax and SoftMax', 'Cross Entropy')
C(15, 'Backpropagation', 'Forward propagation; backpropagation; computational graphs; gradient descent', 'Backpropagation calculus', 'Forward and Backward Propagation', 'building micrograd', 'Gradient descent, how neural networks')
C(15, 'Training deep networks', 'Weight initialisation; batch normalisation; dropout; residual connections; optimisers', 'Weight Initialization', 'Batch Norm', 'Dropout Regularization', 'Resnets', 'Adam Optimization')
C(16, 'CNNs & RNNs', 'Feedforward networks; CNNs; RNNs; LSTMs; GRUs', 'Deep L-Layer', 'Convolutional Net', 'CNN Architectures', 'Recurrent Neural Networks (RNNs)', 'Long Short-Term Memory', 'Gated Recurrent Unit', proj=['CNN image classifier'])
C(16, 'Autoencoders, VAEs & GANs', 'Autoencoders; variational autoencoders; GANs', 'Autoencoders | Deep Learning', 'Variational Autoencoders', 'Generative Adversarial')
C(16, 'Graphs, transformers, diffusion & SSMs', 'Graph neural networks; transformers; diffusion models; state-space models', 'Graph Neural Networks', 'Transformers, the tech behind', 'Diffusion Models: DDPM', 'Mamba and S4')
C(17, 'Frameworks', 'PyTorch; TensorFlow/Keras; JAX; ONNX', 'Introduction to PyTorch', 'Keras 3', 'Machine Learning with JAX', 'ONNX')
# Part 5 — LLMs
C(18, 'Text processing', 'Text processing; tokenisation; stemming; lemmatisation; bag of words; TF-IDF', 'NLP Pipeline', 'Tokenization in Spacy', 'Stemming and Lemmatization', 'Bag Of Words', 'TF-IDF')
C(18, 'Word embeddings', 'Word embeddings; Word2Vec; GloVe; FastText', 'Word Vectors', 'Word2Vec', 'fastText Tutorial')
C(18, 'Language & sequence models', 'Language modelling; sequence modelling; machine translation', 'building makemore', 'makemore Part 2', 'Lecture 5 - Recurrent Neural Networks', 'Sequence to Sequence')
C(18, 'NLP tasks', 'Named-entity recognition; text classification; sentiment analysis; question answering; information extraction', 'Named Entity Recognition', 'Sentiment Analysis', 'Danqi Chen', 'Relation Extraction', 't-53fouKqWI', proj=['spam classifier'])
C(19, 'Attention', 'Attention; self-attention; scaled dot-product attention; queries, keys and values; multi-head attention', 'Attention in transformers', 'Attention for Neural Networks', 'Self-Attention and Transformers', 'Attention is all you need')
C(19, 'Transformer blocks', 'Positional encoding; rotary embeddings; feed-forward networks; residual connections; layer normalisation', 'Positional embeddings', 'Rotary Positional', 'Layer Normalization', 'How might LLMs store facts')
C(19, 'Encoders, decoders & generation', 'Encoder, decoder and encoder–decoder architectures; causal masking; context windows; autoregressive generation', 'Decoder-Only Transformers', 'Encoder-Only Transformers', "Let's build GPT", 'BERT explained')
C(20, 'Tokenisers', 'Tokenisers; byte-pair encoding; SentencePiece; vocabulary design', "Let's build the GPT Tokenizer", 'Overview and Tokenization')
C(20, 'Pretraining', 'Pretraining; next-token prediction; causal and masked language modelling; training loss', 'Deep dive into LLMs', 'Lecture 9 - Pretraining', "Let's reproduce GPT-2", proj=['your own GPT'])
C(20, 'Data', 'Training datasets; deduplication; filtering; contamination', 'Lecture 13: Data 1', 'FineWeb', 'Lecture 12: Evaluation')
C(20, 'Scale & evaluation', 'Scaling laws; compute requirements; distributed training; checkpointing; evaluation benchmarks', 'Scaling laws', 'Resource Accounting', 'Architectures, Hyperparameters', 'Lecture 12: Evaluation', 'Parallelism 1')
C(21, 'Supervised fine-tuning', 'SFT; instruction tuning; domain adaptation; full fine-tuning', 'Post-training by Archit', 'Instruction Tuning', 'What is domain adaptation', proj=['fine-tune & align'])
C(21, 'Parameter-efficient fine-tuning', 'PEFT; LoRA; QLoRA; adapters; prefix/prompt tuning', 'Parameter Efficient', 'Prompt Tuning', 'LoRA: Low-Rank', 'QLoRA')
C(21, 'Preference optimisation & alignment', 'Preference optimisation; DPO; RLHF; GRPO; constitutional approaches', 'Reinforcement Learning with Human Feedback', 'Direct Preference Optimization', 'GRPO', 'RLAIF vs. RLHF', 'After DPO')
C(21, 'Model evaluation', 'Evaluating fine-tuned models', 'AI Eval Concepts', 'Lecture 12: Evaluation')
C(22, 'Number formats & quantisation', 'Quantisation; INT8; INT4; FP16; BF16; FP8', 'Number Formats', 'Quantization explained with PyTorch', 'Quantization (Part I)')
C(22, 'Attention & memory optimisation', 'KV cache; FlashAttention; PagedAttention; memory optimisation', 'The KV Cache', 'Multi-Query Attention', 'FlashAttention', 'PagedAttention')
C(22, 'Serving throughput & latency', 'Continuous batching; speculative decoding; inference serving; latency and throughput optimisation', 'Continuous Batching', 'Speculative Decoding', 'Lecture 10: Inference', 'LLM Deployment Techniques', 'Mastering LLM Inference')
C(22, 'Parallelism & sparsity', 'Tensor, pipeline and model parallelism; mixture of experts; sparse activation', 'Parallelism 1', 'Parallelism 2', 'Mixture of Experts', 'Lecture 4: Mixture of experts')
C(23, 'Architecture families', 'Decoder-only, encoder-only and encoder–decoder models; mixture-of-experts models', 'Transformer-Based Models & Tricks', 'Encoder-Only Transformers', 'Mixtral', 'DeepSeek Rewrote')
C(23, 'Open model families', 'Llama, Qwen, Gemma and Mistral', 'LLaMA explained', 'Qwen3 Technical Report', 'Gemma 3', 'Mixtral')
C(23, 'Multimodal foundation models', 'Vision-language, audio-language and multimodal foundation models', 'Large Multimodal Models', 'Audio Processing with Large Language', 'Native Multimodal')
C(23, 'Reasoning, small & on-device models', 'Reasoning models; small language models; on-device models', 'thinking and reasoning models', 'Language Model Reasoning', 'Tiny LLMs')
# Part 6 — Generative AI
C(24, 'Generative modelling & latent spaces', 'Generative modelling; probability density modelling; latent spaces; autoencoders; VAEs; GANs', 'XZ0PMRWXBEU', 'Maximum Likelihood Learning', 'Lecture 5 - VAEs', 'Lecture 9 - GANs')
C(24, 'Diffusion & flow matching', 'Diffusion models; denoising; latent diffusion; sampling methods', 'AI images and videos actually work', 'DDPM', 'Flow and Diffusion Models', 'Flow Matching', 'Score Functions', 'Latent Diffusion', proj=['diffusion / flow matching'])
C(24, 'Conditioning & image generation', 'Text-to-image; image-to-image; conditioning; guidance', 'Classifier-free Guidance', 'How AI Image Generators Work', 'controlnet')
C(24, 'Video, audio, music & speech generation', 'Text-to-video; audio generation; music generation; speech synthesis; multimodal generation', 'Video Generation', 'Transformers for Applications in Audio', 'Tokenized Like Text', 'jADIVqTut5E', 'Voice Cloning', 'TTS Models', 'Native Multimodal')
C(25, 'Computer vision', 'Computer vision; image classification; object detection; segmentation', 'Image Classification with CNNs', 'Object Detection', 'YOLO Algorithm', 'Image Segmentation')
C(25, 'Vision–language', 'OCR; image captioning; vision transformers; image and cross-modal embeddings; vision-language models', 'Optical Character Recognition', 'Vision Transformer', 'CLIP', 'Vision and Language', 'Large Multimodal Models', 'Lecture 7: Recurrent Neural Networks')
C(25, 'Audio & speech', 'Audio processing; speech recognition; text-to-speech; speaker recognition; audio-language models', 'Sound and Waveforms', 'Mel Spectrograms', 'Automatic Speech Recognition', 'Whisper', 'X-vectors', 'Voice Cloning', 'Audio Processing with Large Language')
C(25, 'Video', 'Video understanding; video generation', 'Video Understanding', 'Video Generation', proj=['multimodal demo'])
# Part 7 — Agents
C(26, 'Agent architecture & tool use', 'Agent architecture; agent loops; tool calling; function calling; structured outputs', 'LLM Agents: History', 'Effective Agents', 'Tool Calling', 'Function Calling', 'Pydantic is all you need')
C(26, 'Planning & reasoning', 'Planning; task decomposition; multi-step reasoning; reflection', 'agentic workflows', 'LLM Reasoning by Denny', 'Query Translation -- Decomposition', 'Reasoning, Memory & Planning')
C(26, 'Memory & retrieval', 'Working memory; long-term memory; retrieval (RAG)', 'RAG From Scratch: Part 1', 'RAG from scratch: Part 10', 'RAPTOR', 'Stateful agents', proj=['research assistant'])
C(26, 'Reliability & safety', 'Human-in-the-loop; agent evaluation; error recovery; permissions and safety', 'human-in-the-loop', 'Tips for building AI agents', 'Deep Dive on LLM Evaluation', 'Prompt Injection', 'Agentic AI Safety')
C(27, 'Frameworks', 'LangChain; LangGraph; LlamaIndex; Hugging Face Transformers', 'LangChain Crash Course', 'LangGraph Complete Course', 'LlamaIndex', 'Getting Started With Hugging Face')
C(27, 'Protocols & APIs', 'Model Context Protocol; agent communication protocols (A2A); OpenAI-compatible APIs', 'Model Context Protocol', 'Agent2Agent', 'OpenAI-Compatible')
C(27, 'Orchestration', 'Tool orchestration; workflow engines; multi-agent systems', 'Durable Execution', 'AutoGen', 'LangGraph Complete Course', proj=['AI search', 'coding assistant'])
C(28, 'Multi-agent & hierarchical agents', 'Multi-agent coordination; hierarchical agents; research agents', 'Hierarchical multi-agent', 'Multi-Agent Systems in Era', 'Automate Science', proj=['multi-agent research'])
C(28, 'Coding, browser & computer-use agents', 'Coding agents; browser agents; computer-use agents', 'Agents for Software Development', 'coding-agent harness', 'Multimodal Autonomous', 'Computer Use Agents')
C(28, 'Production agents', 'Persistent memory; observability; testing; security; sandboxing; reliable execution; long-running tasks', 'Stateful agents', 'Langfuse', 'Secure Sandboxes', 'Need Sandboxes', 'run for hours', 'Durable Execution', proj=['user-controlled memory'])
# Part 8 — Infrastructure
C(29, 'Linux, command line, Bash & Git', 'Linux; command-line interfaces; Bash scripting; Git and GitHub', 'Introduction to the Shell', 'Command-line Environment', 'Shell Tools and Scripting', 'Version Control and Git')
C(29, 'Networking, HTTP & APIs', 'Networking; HTTP and HTTPS; APIs', 'The network edge', 'The Web and HTTP', 'HTTP Crash Course', 'REST API', 'APIs Explained')
C(29, 'Containers & virtualisation', 'Docker; Kubernetes; virtualisation', 'Virtualization Explained', 'Hypervisor', 'Docker Crash Course', 'Docker Compose', 'Kubernetes Crash Course')
C(29, 'Cloud computing', 'Cloud computing; AWS; Google Cloud; Microsoft Azure', 'Cloud Computing Explained', 'AWS Services', 'Google Cloud Services', 'AZ-900')
C(29, 'Storage & databases', 'Storage systems; object storage; databases; Redis; PostgreSQL; distributed systems', 'Block vs. File Storage', 'Object Storage', 'PostgreSQL Crash Course', 'Redis Crash Course', 'Modern SQL', '5.1: Replication')
C(30, 'Parallelism strategies', 'Data, tensor, pipeline and expert parallelism; distributed optimisation (ZeRO)', 'Parallelism 1', 'Parallelism 2', 'Distributed Data Parallel', 'Fully Sharded', 'Megatron-LM', 'Ultra-Scale')
C(30, 'Communication', 'Gradient synchronisation; all-reduce; communication overhead', 'All-Reduce', 'NCCL', 'Networking Fabric')
C(30, 'Clusters & operations', 'GPU clusters; multi-node training; fault tolerance; checkpoint recovery; job scheduling', 'GPU cluster', 'Multinode DDP', 'Fault Tolerance Training', 'state dictionary', 'Slurm', proj=['multi-GPU training'])
C(31, 'Deployment & API servers', 'Model deployment; API servers; batch inference; streaming generation', 'Lecture 05: Deployment', 'FastAPI, Docker', 'Batch: Preparing a scoring', 'Server-Sent Events', 'Streaming LLM Responses')
C(31, 'Traffic management', 'Model gateways; request routing; load balancing; autoscaling; caching; rate limiting', 'API Gateway', 'LiteLLM', 'LOAD BALANCER', 'Kubernetes Autoscaling', 'Cache Systems', 'Rate Limiter')
C(31, 'Operations', 'Monitoring; logging; model versioning; cost optimisation', 'ML monitoring', 'Model Drift', 'Lab 08: Monitoring', 'Model registry', 'Cost-Efficient LLM Serving', proj=['serving stack'])
C(31, 'Serving tools', 'vLLM; Hugging Face TGI; NVIDIA Triton; Ray; DeepSpeed; FSDP; Kubernetes', 'vLLM: Easy, Fast', 'Text Generation Inference', 'Triton Inference Server', 'Ray in 30 min', 'DeepSpeed', 'FSDP', 'KServe')

RES = [
    dict(t='Free textbooks', items=[
        L('Mathematics for Machine Learning', 'https://mml-book.github.io/'),
        L('Linear Algebra Done Right (open access)', 'https://linear.axler.net/'),
        L('An Introduction to Statistical Learning', 'https://www.statlearning.com/'),
        L('Understanding Deep Learning (Simon Prince)', 'https://udlbook.github.io/udlbook/'),
        L('Dive into Deep Learning', 'https://d2l.ai/'),
        L('Deep Learning (Goodfellow, Bengio, Courville)', 'https://www.deeplearningbook.org/'),
        L('Reinforcement Learning: An Introduction (Sutton & Barto)', 'http://incompleteideas.net/book/the-book-2nd.html'),
        L('Speech and Language Processing (Jurafsky & Martin)', 'https://web.stanford.edu/~jurafsky/slp3/'),
        L('Operating Systems: Three Easy Pieces', 'https://pages.cs.wisc.edu/~remzi/OSTEP/'),
        L('Convex Optimization (Boyd & Vandenberghe)', 'https://web.stanford.edu/~boyd/cvxbook/')]),
    dict(t='Practice', items=[
        L('Khan Academy maths', f'{KHAN}/math'),
        L('Stat 110 problems', 'http://stat110.net'),
        L('NeetCode roadmap', 'https://neetcode.io/roadmap'),
        L('Kaggle Learn & competitions', 'https://www.kaggle.com/learn'),
        L('Stanford CS336 assignments', 'https://stanford-cs336.github.io/'),
        L('CS231n assignments', 'https://cs231n.github.io/')]),
    dict(t='Free compute', items=[
        L('Google Colab (free GPU)', 'https://colab.research.google.com/'),
        L('Kaggle notebooks (free GPUs, including 2×T4)', 'https://www.kaggle.com/code'),
        L('Hugging Face Spaces (host demos)', 'https://huggingface.co/spaces')]),
    dict(t='Courses with free materials', items=[
        L('Hugging Face LLM course', 'https://huggingface.co/learn/llm-course'),
        L('Hugging Face agents course', 'https://huggingface.co/learn/agents-course'),
        L('Hugging Face deep RL course', 'https://huggingface.co/learn/deep-rl-course'),
        L('Full Stack Deep Learning', 'https://fullstackdeeplearning.com/course/2022/'),
        L('MLOps Zoomcamp', 'https://github.com/DataTalksClub/mlops-zoomcamp')]),
    dict(t='Keep up with research', items=[
        L('arXiv cs.LG (new papers)', 'https://arxiv.org/list/cs.LG/recent'),
        L('Hugging Face daily papers', 'https://huggingface.co/papers'),
        L('Lilian Weng’s blog', 'https://lilianweng.github.io/'),
        L('Sebastian Raschka — Ahead of AI', 'https://magazine.sebastianraschka.com/'),
        L('Distill (interactive ML articles)', 'https://distill.pub/')]),
]
