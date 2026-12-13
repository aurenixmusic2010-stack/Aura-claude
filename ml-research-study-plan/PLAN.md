# AI & ML research study plan

From algebra to training, aligning and serving your own LLM and shipping five agent systems, **30 minutes a day**. **194 weeks** (about 3 years 9 months; about 1 year 10 months at 1 hour a day), **927 free videos** (about 410 hours), each checked for its real title and length.

**How each week works:** on weekdays watch about 25 minutes of the week’s videos at 1.25× speed; at the weekend do the “Do” task. Long lectures are split across weeks, and each part link starts at the right minute. 27 weeks are project weeks with no videos.

**Order:** the curriculum’s 31 sections are taught in prerequisite order. Linux, Bash and Git (§29) come with Python; reinforcement learning (§13) comes after deep learning; infrastructure (§29–§31) comes before agents (§26–§28), so the agent projects can run on models you serve yourself.

For the interactive version with checkboxes, a timeline and dates from your start date, open `index.html` in a browser.

## Overview

| Weeks | Phase | Deliverable |
|---|---|---|
| 1–8 | [Foundations](#phase-found) | Comfortable with numbers, algebra, functions, logs, sequences, complex numbers, logic, sets and proofs. |
| 9–23 | [Python](#phase-py) | You write clean, tested Python with classes, generators, decorators, type hints and async code; you live in the terminal and Git; you use the scientific Python stack. |
| 24–32 | [Linear algebra](#phase-la) | You can compute and explain matrix products, rank, inverses, eigenvectors, projections, SVD and PCA — and see them in NumPy. |
| 33–36 | [Calculus](#phase-calc) | You can differentiate and integrate, compute gradients, Jacobians and Hessians by hand, and approximate derivatives and integrals numerically. |
| 37–44 | [Probability](#phase-prob) | You can model uncertainty with distributions, compute expectations, test hypotheses, estimate parameters by maximum likelihood, and reason with entropy and KL divergence. |
| 45–47 | [Optimisation](#phase-opt) | You can implement gradient descent, SGD, momentum and Adam(W) from scratch, recognise convex problems, solve constrained ones with Lagrange/KKT, and avoid numerical blow-ups. |
| 48–55 | [C/C++](#phase-cpp) | You can manage memory by hand, write modern C++ (classes, templates, smart pointers, move semantics), use threads, and make code fast with caches and SIMD. |
| 56–73 | [CS fundamentals](#phase-cs) | You can pick and analyse the right data structure and algorithm, and explain how compilers, languages, networks, operating systems, databases and distributed systems work. |
| 74–93 | [Classical ML](#phase-ml) | Four finished projects: house-price prediction, a spam classifier, customer segmentation and fraud/anomaly detection, tracked with MLflow or W&B. |
| 94–104 | [Deep learning](#phase-dl) | Networks you trained yourself in PyTorch: an MLP, a CNN image classifier, an RNN/LSTM, a VAE and a GNN — plus the same model in Keras and JAX and exported to ONNX. |
| 105–112 | [RL](#phase-rl) | An RL agent you built: tabular Q-learning, then DQN and PPO on Gymnasium environments, with learning curves. |
| 113–118 | [NLP](#phase-nlp) | Classic NLP pipelines (tokenise, TF-IDF, NER) and neural language models (word2vec, makemore, a seq2seq translator); the fine-tuned sentiment classifier follows in the first Transformer weeks. |
| 119–144 | [LLMs](#phase-llm) | A GPT you trained from scratch with your own tokenizer, a LoRA/QLoRA fine-tune aligned with DPO, and a quantised model served fast — and you can explain Llama, Qwen, Gemma and Mistral. |
| 145–158 | [GenAI & multimodal](#phase-gen) | A diffusion model you trained (flow matching on images), a CLIP-style retrieval demo, and a speech pipeline (Whisper ASR + TTS). |
| 159–172 | [Infrastructure](#phase-infra) | A model served behind a FastAPI/vLLM endpoint in Docker on Kubernetes with autoscaling, streaming, caching, rate limits and monitoring — and a multi-GPU training run with DDP/FSDP. |
| 173–194 | [Agents](#phase-agents) | Five agent projects: a personal research assistant, an AI search engine, a coding assistant on an open model, a multi-agent research system and an assistant with user-controlled memory. |

## Topic coverage (§1–§31)

| Topic | Covers | Weeks |
|---|---|---|
| §1 Numbers & arithmetic | Arithmetic and number systems; fractions, ratios and percentages | [1](#week-1) |
| §1 Algebra | Exponents and logarithms; algebraic expressions; equations and inequalities; functions and graphs; polynomials | [1](#week-1), [2](#week-2), [3](#week-3) |
| §1 Sequences, series & complex numbers | Sequences and series; complex numbers (plus trigonometry and e^iπ) | [3](#week-3), [4](#week-4) |
| §1 Logic, sets & proofs | Logic and propositions; set theory; mathematical proof techniques | [5](#week-5), [6](#week-6), [7](#week-7) |
| §1 Discrete mathematics | Counting, relations, recursion, graphs, discrete probability | [7](#week-7), [8](#week-8) |
| §2 Vectors, matrices & tensors | Scalars; vectors; matrices; tensors; matrix addition and multiplication; dot and cross products | [24](#week-24), [25](#week-25) |
| §2 Linear transformations & spaces | Linear transformations; vector spaces; basis and dimension; linear independence; rank | [24](#week-24), [25](#week-25), [27](#week-27), [28](#week-28) |
| §2 Determinants, inverses & eigenvectors | Determinants; inverse matrices; eigenvalues and eigenvectors | [24](#week-24), [25](#week-25), [29](#week-29), [30](#week-30) |
| §2 Orthogonality, projections, SVD & PCA | Orthogonality; projections; singular value decomposition; principal component analysis | [28](#week-28), [29](#week-29), [31](#week-31), [32](#week-32), [47](#week-47) |
| §3 Single-variable calculus | Limits; continuity; differentiation; integration; Taylor series | [33](#week-33), [34](#week-34) |
| §3 Multivariable calculus | Partial derivatives; gradients; directional derivatives; chain rule; Jacobians; Hessians | [34](#week-34), [35](#week-35) |
| §3 Vector & matrix calculus | Gradient fields; vector calculus (divergence, curl); matrix calculus for ML | [34](#week-34), [35](#week-35), [36](#week-36) |
| §3 Numerical calculus | Numerical differentiation; numerical integration | [36](#week-36) |
| §4 Probability theory | Probability; conditional probability; Bayes’ theorem | [37](#week-37), [38](#week-38), [41](#week-41) |
| §4 Random variables & distributions | Random variables; distributions; Bernoulli, binomial, Poisson and normal; expected value; variance | [39](#week-39), [40](#week-40), [42](#week-42), [43](#week-43) |
| §4 Statistics | Covariance and correlation; sampling; hypothesis testing; confidence intervals | [42](#week-42), [43](#week-43) |
| §4 Estimation & Bayesian statistics | Maximum likelihood estimation; Bayesian statistics | [43](#week-43), [44](#week-44) |
| §4 Information theory | Entropy; information theory; mutual information; KL divergence | [44](#week-44) |
| §5 Gradient-based optimisation | Gradient descent; SGD; mini-batch; momentum; Adam and AdamW | [45](#week-45) |
| §5 Convex & constrained optimisation | Convex optimisation; constrained optimisation (Lagrange, KKT) | [46](#week-46) |
| §5 Numerics | Numerical stability; floating-point arithmetic; numerical linear algebra | [47](#week-47) |
| §5 Quantisation mathematics | Number formats and quantisation maths (taught where it is used, in LLM inference) | [138](#week-138) |
| §6 Python basics | Variables and types; strings and numbers; conditions; loops; functions; recursion | [9](#week-9), [10](#week-10), [11](#week-11) |
| §6 Python data structures, files & errors | Lists, tuples, dictionaries, sets; file handling; exceptions; modules and packages | [10](#week-10), [11](#week-11), [12](#week-12) |
| §6 Object-oriented & advanced Python | OOP; classes and inheritance; iterators and generators; decorators; type hints | [13](#week-13), [14](#week-14), [15](#week-15), [16](#week-16) |
| §6 Python tooling | Virtual environments; APIs; asynchronous programming; unit testing; debugging | [12](#week-12), [16](#week-16) |
| §6 Scientific Python | NumPy; Pandas; Matplotlib; SciPy; SymPy; Seaborn; Jupyter | [19](#week-19), [20](#week-20), [21](#week-21), [22](#week-22), [23](#week-23) |
| §7 C: memory & pointers | Memory management; pointers; structures; memory allocation | [48](#week-48), [50](#week-50), [51](#week-51) |
| §7 Modern C++ | References; classes; object-oriented design; templates; smart pointers; move semantics | [52](#week-52), [53](#week-53) |
| §7 Data structures & algorithms in C/C++ | Data structures; algorithms | [49](#week-49), [51](#week-51), [53](#week-53) |
| §7 Performance & concurrency | Concurrency; multithreading; CPU optimisation; profiling; SIMD; cache-aware programming; parallel computing | [53](#week-53), [54](#week-54), [55](#week-55) |
| §8 Data structures | Arrays; linked lists; stacks and queues; hash tables; trees; BSTs; heaps; graphs | [56](#week-56), [57](#week-57), [58](#week-58), [59](#week-59) |
| §8 Algorithms & complexity | Sorting; searching; dynamic programming; graph algorithms; time and space complexity; Big-O | [56](#week-56), [57](#week-57), [59](#week-59), [60](#week-60), [61](#week-61), [62](#week-62) |
| §8 Compilers & programming-language theory | Compiler design; programming-language theory | [63](#week-63), [64](#week-64) |
| §8 Networks & operating systems | Computer networks; operating systems | [65](#week-65), [66](#week-66), [67](#week-67), [68](#week-68), [69](#week-69) |
| §8 Databases & distributed systems | Databases; distributed systems | [70](#week-70), [71](#week-71), [73](#week-73) |
| §10 What ML is; data & features | What ML is; features and labels; datasets; training, validation and testing; preprocessing; feature engineering | [74](#week-74), [76](#week-76), [78](#week-78) |
| §10 Generalisation | Model selection; bias and variance; overfitting and underfitting; regularisation; generalisation | [75](#week-75), [76](#week-76), [77](#week-77), [78](#week-78) |
| §10 Validation, metrics, tuning & leakage | Cross-validation; evaluation metrics; hyperparameter tuning; data leakage | [77](#week-77), [78](#week-78), [79](#week-79) |
| §10 Interpretability | Model interpretability (SHAP, partial dependence, permutation importance) | [84](#week-84) |
| §11 Regression | Linear, multiple and polynomial regression; regression | [74](#week-74), [75](#week-75) |
| §11 Classification | Logistic regression; Naive Bayes; k-nearest neighbours; SVMs; classification | [75](#week-75), [80](#week-80), [83](#week-83) |
| §11 Trees & ensembles | Decision trees; random forests; gradient boosting; XGBoost; LightGBM; CatBoost | [80](#week-80), [81](#week-81), [82](#week-82), [84](#week-84) |
| §11 Supervised projects | Project 1 house-price prediction; Project 2 spam classifier | [82](#week-82), [85](#week-85), [86](#week-86), [87](#week-87) |
| §12 Clustering | K-means; hierarchical clustering; DBSCAN; Gaussian mixture models | [88](#week-88), [90](#week-90) |
| §12 Dimensionality reduction | Dimensionality reduction; PCA; t-SNE; UMAP | [32](#week-32), [88](#week-88), [89](#week-89) |
| §12 Anomalies & association rules | Anomaly detection; association-rule learning | [89](#week-89), [91](#week-91), [92](#week-92) |
| §13 RL foundations | Agents and environments; states and actions; rewards; policies; value functions; MDPs; Bellman equations | [105](#week-105), [106](#week-106) |
| §13 Value-based RL | Q-learning; deep Q-networks | [107](#week-107), [108](#week-108), [109](#week-109) |
| §13 Policy-based RL | Policy gradients; actor-critic methods; PPO | [108](#week-108), [109](#week-109), [110](#week-110), [111](#week-111), [112](#week-112) |
| §13 Model-based & multi-agent RL | Model-based RL; multi-agent RL | [110](#week-110) |
| §14 ML tools | scikit-learn; XGBoost; LightGBM; Jupyter; MLflow; Weights & Biases; Optuna; DVC | [76](#week-76), [79](#week-79), [82](#week-82), [84](#week-84), [93](#week-93) |
| §15 Neurons & layers | Artificial neurons; perceptrons; layers; weights and biases | [94](#week-94) |
| §15 Activations & losses | Activation functions (sigmoid, tanh, ReLU, leaky ReLU, softmax); loss functions | [95](#week-95), [98](#week-98) |
| §15 Backpropagation | Forward propagation; backpropagation; computational graphs; gradient descent | [94](#week-94), [95](#week-95), [96](#week-96) |
| §15 Training deep networks | Weight initialisation; batch normalisation; dropout; residual connections; optimisers | [45](#week-45), [98](#week-98), [99](#week-99) |
| §16 CNNs & RNNs | Feedforward networks; CNNs; RNNs; LSTMs; GRUs | [95](#week-95), [99](#week-99), [100](#week-100), [101](#week-101), [102](#week-102) |
| §16 Autoencoders, VAEs & GANs | Autoencoders; variational autoencoders; GANs | [103](#week-103) |
| §16 Graphs, transformers, diffusion & SSMs | Graph neural networks; transformers; diffusion models; state-space models | [103](#week-103), [119](#week-119), [130](#week-130), [147](#week-147) |
| §17 Frameworks | PyTorch; TensorFlow/Keras; JAX; ONNX | [97](#week-97), [104](#week-104) |
| §18 Text processing | Text processing; tokenisation; stemming; lemmatisation; bag of words; TF-IDF | [113](#week-113), [114](#week-114) |
| §18 Word embeddings | Word embeddings; Word2Vec; GloVe; FastText | [114](#week-114), [115](#week-115) |
| §18 Language & sequence models | Language modelling; sequence modelling; machine translation | [116](#week-116), [117](#week-117), [118](#week-118) |
| §18 NLP tasks | Named-entity recognition; text classification; sentiment analysis; question answering; information extraction | [87](#week-87), [113](#week-113), [114](#week-114), [122](#week-122), [144](#week-144) |
| §19 Attention | Attention; self-attention; scaled dot-product attention; queries, keys and values; multi-head attention | [119](#week-119), [120](#week-120) |
| §19 Transformer blocks | Positional encoding; rotary embeddings; feed-forward networks; residual connections; layer normalisation | [120](#week-120), [142](#week-142), [143](#week-143) |
| §19 Encoders, decoders & generation | Encoder, decoder and encoder–decoder architectures; causal masking; context windows; autoregressive generation | [121](#week-121), [122](#week-122) |
| §20 Tokenisers | Tokenisers; byte-pair encoding; SentencePiece; vocabulary design | [124](#week-124), [125](#week-125) |
| §20 Pretraining | Pretraining; next-token prediction; causal and masked language modelling; training loss | [123](#week-123), [124](#week-124), [126](#week-126), [128](#week-128), [129](#week-129), [131](#week-131) |
| §20 Data | Training datasets; deduplication; filtering; contamination | [127](#week-127), [128](#week-128), [130](#week-130) |
| §20 Scale & evaluation | Scaling laws; compute requirements; distributed training; checkpointing; evaluation benchmarks | [125](#week-125), [126](#week-126), [127](#week-127), [130](#week-130), [162](#week-162) |
| §21 Supervised fine-tuning | SFT; instruction tuning; domain adaptation; full fine-tuning | [132](#week-132), [135](#week-135), [136](#week-136), [137](#week-137) |
| §21 Parameter-efficient fine-tuning | PEFT; LoRA; QLoRA; adapters; prefix/prompt tuning | [133](#week-133) |
| §21 Preference optimisation & alignment | Preference optimisation; DPO; RLHF; GRPO; constitutional approaches | [133](#week-133), [134](#week-134), [135](#week-135) |
| §21 Model evaluation | Evaluating fine-tuned models | [130](#week-130), [135](#week-135) |
| §22 Number formats & quantisation | Quantisation; INT8; INT4; FP16; BF16; FP8 | [138](#week-138) |
| §22 Attention & memory optimisation | KV cache; FlashAttention; PagedAttention; memory optimisation | [139](#week-139) |
| §22 Serving throughput & latency | Continuous batching; speculative decoding; inference serving; latency and throughput optimisation | [139](#week-139), [140](#week-140), [141](#week-141) |
| §22 Parallelism & sparsity | Tensor, pipeline and model parallelism; mixture of experts; sparse activation | [141](#week-141), [162](#week-162) |
| §23 Architecture families | Decoder-only, encoder-only and encoder–decoder models; mixture-of-experts models | [122](#week-122), [142](#week-142), [143](#week-143), [144](#week-144) |
| §23 Open model families | Llama, Qwen, Gemma and Mistral | [142](#week-142), [143](#week-143) |
| §23 Multimodal foundation models | Vision-language, audio-language and multimodal foundation models | [152](#week-152), [155](#week-155), [157](#week-157) |
| §23 Reasoning, small & on-device models | Reasoning models; small language models; on-device models | [144](#week-144) |
| §24 Generative modelling & latent spaces | Generative modelling; probability density modelling; latent spaces; autoencoders; VAEs; GANs | [145](#week-145), [146](#week-146), [147](#week-147) |
| §24 Diffusion & flow matching | Diffusion models; denoising; latent diffusion; sampling methods | [147](#week-147), [148](#week-148), [149](#week-149), [150](#week-150) |
| §24 Conditioning & image generation | Text-to-image; image-to-image; conditioning; guidance | [149](#week-149) |
| §24 Video, audio, music & speech generation | Text-to-video; audio generation; music generation; speech synthesis; multimodal generation | [151](#week-151), [152](#week-152) |
| §25 Computer vision | Computer vision; image classification; object detection; segmentation | [100](#week-100), [153](#week-153) |
| §25 Vision–language | OCR; image captioning; vision transformers; image and cross-modal embeddings; vision-language models | [101](#week-101), [154](#week-154), [155](#week-155) |
| §25 Audio & speech | Audio processing; speech recognition; text-to-speech; speaker recognition; audio-language models | [152](#week-152), [155](#week-155), [156](#week-156), [157](#week-157) |
| §25 Video | Video understanding; video generation | [151](#week-151), [157](#week-157), [158](#week-158) |
| §26 Agent architecture & tool use | Agent architecture; agent loops; tool calling; function calling; structured outputs | [173](#week-173), [174](#week-174) |
| §26 Planning & reasoning | Planning; task decomposition; multi-step reasoning; reflection | [173](#week-173), [174](#week-174), [175](#week-175) |
| §26 Memory & retrieval | Working memory; long-term memory; retrieval (RAG) | [174](#week-174), [175](#week-175), [176](#week-176), [178](#week-178), [179](#week-179) |
| §26 Reliability & safety | Human-in-the-loop; agent evaluation; error recovery; permissions and safety | [176](#week-176), [177](#week-177) |
| §27 Frameworks | LangChain; LangGraph; LlamaIndex; Hugging Face Transformers | [180](#week-180), [181](#week-181) |
| §27 Protocols & APIs | Model Context Protocol; agent communication protocols (A2A); OpenAI-compatible APIs | [182](#week-182), [183](#week-183) |
| §27 Orchestration | Tool orchestration; workflow engines; multi-agent systems | [180](#week-180), [181](#week-181), [183](#week-183), [184](#week-184), [185](#week-185), [186](#week-186), [187](#week-187) |
| §28 Multi-agent & hierarchical agents | Multi-agent coordination; hierarchical agents; research agents | [188](#week-188), [191](#week-191), [192](#week-192) |
| §28 Coding, browser & computer-use agents | Coding agents; browser agents; computer-use agents | [188](#week-188), [189](#week-189), [190](#week-190) |
| §28 Production agents | Persistent memory; observability; testing; security; sandboxing; reliable execution; long-running tasks | [176](#week-176), [183](#week-183), [190](#week-190), [193](#week-193), [194](#week-194) |
| §29 Linux, command line, Bash & Git | Linux; command-line interfaces; Bash scripting; Git and GitHub | [17](#week-17), [18](#week-18) |
| §29 Networking, HTTP & APIs | Networking; HTTP and HTTPS; APIs | [65](#week-65), [161](#week-161) |
| §29 Containers & virtualisation | Docker; Kubernetes; virtualisation | [159](#week-159), [160](#week-160) |
| §29 Cloud computing | Cloud computing; AWS; Google Cloud; Microsoft Azure | [160](#week-160) |
| §29 Storage & databases | Storage systems; object storage; databases; Redis; PostgreSQL; distributed systems | [70](#week-70), [73](#week-73), [160](#week-160), [161](#week-161) |
| §30 Parallelism strategies | Data, tensor, pipeline and expert parallelism; distributed optimisation (ZeRO) | [162](#week-162), [163](#week-163), [164](#week-164), [165](#week-165) |
| §30 Communication | Gradient synchronisation; all-reduce; communication overhead | [163](#week-163), [164](#week-164), [165](#week-165) |
| §30 Clusters & operations | GPU clusters; multi-node training; fault tolerance; checkpoint recovery; job scheduling | [163](#week-163), [165](#week-165), [166](#week-166) |
| §31 Deployment & API servers | Model deployment; API servers; batch inference; streaming generation | [167](#week-167), [169](#week-169) |
| §31 Traffic management | Model gateways; request routing; load balancing; autoscaling; caching; rate limiting | [168](#week-168), [169](#week-169) |
| §31 Operations | Monitoring; logging; model versioning; cost optimisation | [93](#week-93), [168](#week-168), [169](#week-169), [171](#week-171), [172](#week-172) |
| §31 Serving tools | vLLM; Hugging Face TGI; NVIDIA Triton; Ray; DeepSpeed; FSDP; Kubernetes | [163](#week-163), [164](#week-164), [167](#week-167), [168](#week-168) |

<a id="phase-found"></a>

## Algebra & mathematical foundations

*Part 1 · Mathematics · §1 · weeks 1–8 (8 weeks)*

**Deliverable:** Comfortable with numbers, algebra, functions, logs, sequences, complex numbers, logic, sets and proofs.

Start here even if school maths feels fine: every later formula in ML is built from these pieces. Do the Khan Academy exercises for each topic; watching is not enough.

### Numbers, algebra, functions, logs, sequences, trig & complex numbers — weeks 1–4 (§1)

- [Khan Academy Algebra 1](https://www.khanacademy.org/math/algebra)
- [Khan Academy Algebra 2](https://www.khanacademy.org/math/algebra2)
- [Khan Academy Precalculus (trig, complex numbers, series)](https://www.khanacademy.org/math/precalculus)
- [Desmos graphing calculator](https://www.desmos.com/calculator)

<a id="week-1"></a>

#### Week 1 · part 1 of 4 · §1

- [Types of numbers: natural, integer, rational, irrational, real](https://www.youtube.com/watch?v=QUGmwPwtbpg) — Professor Dave Explains · 9 min
- [What Are Fractions? - Math Antics](https://www.youtube.com/watch?v=I1u3pM9g9o8) — mathantics · 12 min
- [Math Antics - Ratios And Rates](https://www.youtube.com/watch?v=RQ2nYUBVvqI) — mathantics · 9 min
- [Math Antics - What Are Percentages?](https://www.youtube.com/watch?v=JeVSmq1Nrpw) — mathantics · 9 min
- [Math Antics - Calculating Percent Change](https://www.youtube.com/watch?v=5nZEUpZX_P0) — mathantics · 13 min
- [College Algebra — full course (Dr. Linda Green)](https://www.youtube.com/watch?v=LwCRRUa8yTU) — freeCodeCamp.org · 2 h 1 min · watch 0:00 → 2:01:00

*2 h 53 min of video this week (≈ 2 h 18 min at 1.25×)*

- **Do:** Khan Academy: fractions, ratios, percentages and the properties of numbers — practise each until you get 100%.

<a id="week-2"></a>

#### Week 2 · part 2 of 4 · §1

- [College Algebra — full course (Dr. Linda Green)](https://www.youtube.com/watch?v=LwCRRUa8yTU&t=7260s) — freeCodeCamp.org · 2 h 42 min · watch 2:01:00 → 4:43:00

*2 h 42 min of video this week (≈ 2 h 10 min at 1.25×)*

- **Do:** Watch College Algebra with a pencil: pause before every worked example and solve it first. This week: equations, inequalities, functions and graphs, transformations, quadratics.

<a id="week-3"></a>

#### Week 3 · part 3 of 4 · §1

- [College Algebra — full course (Dr. Linda Green)](https://www.youtube.com/watch?v=LwCRRUa8yTU&t=16980s) — freeCodeCamp.org · 2 h 1 min · watch 4:43:00 → 6:43:47
- [Triangle of Power](https://www.youtube.com/watch?v=sULa9Lc4pck) — 3Blue1Brown · 8 min
- [Logs (logarithms)](https://www.youtube.com/watch?v=VSi0Z04fWj0) — StatQuest · 16 min
- [Introduction to arithmetic sequences](https://www.youtube.com/watch?v=_cooC3yG_p0) — Khan Academy · 7 min

*2 h 31 min of video this week (≈ 2 h 1 min at 1.25×)*

- **Do:** Finish College Algebra (polynomials, rational, exponential and logarithmic functions).
- **Do:** Solve 20 log problems by first rewriting each one as an exponent (the triangle of power).

<a id="week-4"></a>

#### Week 4 · part 4 of 4 · §1

- [Introduction to geometric sequences](https://www.youtube.com/watch?v=pXo0bG4iAyg) — Khan Academy · 11 min
- [Geometric series](https://www.youtube.com/watch?v=CecgFWTg9pQ) — Khan Academy · 4 min
- [Sum of an infinite geometric series](https://www.youtube.com/watch?v=b-7kCymoUpg) — Khan Academy · 5 min
- [Sigma notation for sums](https://www.youtube.com/watch?v=5jwXThH6fg4) — Khan Academy · 4 min
- [Unit Circle Definition of Trig Functions](https://www.youtube.com/watch?v=ZffZvSH285c) — Khan Academy · 10 min
- [Introduction to radians](https://www.youtube.com/watch?v=EnwWxMZVBeg) — Khan Academy · 11 min
- [Graph of the sine function](https://www.youtube.com/watch?v=2zoiW4PdVKo) — Khan Academy · 8 min
- [Imaginary Numbers Are Real \[Part 1: Introduction\]](https://www.youtube.com/watch?v=T647CGsuOVU) — Welch Labs · 6 min
- [Imaginary Numbers Are Real \[Part 2: A Little History\]](https://www.youtube.com/watch?v=2HrSG0fdxLY) — Welch Labs · 5 min
- [Imaginary Numbers Are Real \[Part 3: Cardan's Problem\]](https://www.youtube.com/watch?v=N9QOLrfcKNc) — Welch Labs · 5 min
- [Imaginary Numbers Are Real \[Part 4: Bombelli's Solution\]](https://www.youtube.com/watch?v=DThAoT3q2V4) — Welch Labs · 3 min
- [Imaginary Numbers Are Real \[Part 5: Numbers are Two Dimensional\]](https://www.youtube.com/watch?v=65wYmy8Pf-Y) — Welch Labs · 5 min
- [Imaginary Numbers Are Real \[Part 6: The Complex Plane\]](https://www.youtube.com/watch?v=z5IG_6_zPDo) — Welch Labs · 4 min
- [Imaginary Numbers Are Real \[Part 7: Complex Multiplication\]](https://www.youtube.com/watch?v=YHvR8siIiD0) — Welch Labs · 4 min
- [Imaginary Numbers Are Real \[Part 8: Math Wizardry\]](https://www.youtube.com/watch?v=iecUL8_OxrU) — Welch Labs · 5 min
- [Imaginary Numbers Are Real \[Part 9: Closure\]](https://www.youtube.com/watch?v=dLn5H69lS0w) — Welch Labs · 6 min
- [Imaginary Numbers Are Real \[Part 10: Complex Functions\]](https://www.youtube.com/watch?v=pNp8Qf20-sA) — Welch Labs · 7 min
- [Imaginary Numbers Are Real \[Part 11: Wandering in 4 Dimensions\]](https://www.youtube.com/watch?v=0hiWbdc8QEk) — Welch Labs · 8 min
- [Imaginary Numbers Are Real \[Part 12: Riemann's Solution\]](https://www.youtube.com/watch?v=DpUmrKOQhAM) — Welch Labs · 4 min
- [Imaginary Numbers Are Real \[Part 13: Riemann Surfaces\]](https://www.youtube.com/watch?v=4MmSZrAlqKc) — Welch Labs · 14 min
- [The most beautiful equation in math, explained visually \[Euler’s Formula\]](https://www.youtube.com/watch?v=f8CXG7dS-D0) — Welch Labs · 27 min
- [e^(iπ) in 3.14 minutes, using dynamics \| DE5](https://www.youtube.com/watch?v=v0YEaeIClKY) — 3Blue1Brown · 4 min

*2 h 39 min of video this week (≈ 2 h 7 min at 1.25×)*

- **Do:** Write the nth term and the sum of 3 arithmetic and 3 geometric sequences; check the sums on Desmos.
- **Do:** Draw the unit circle from memory with sin and cos at 0, π/6, π/4, π/3, π/2.
- **Do:** Multiply (2+3i)(1−i) by hand and plot both numbers and the result on the complex plane.

### Logic, sets, proofs & discrete mathematics — weeks 5–8 (§1)

- [Book of Proof (free textbook)](https://www.people.vcu.edu/~rhammack/BookOfProof/)

<a id="week-5"></a>

#### Week 5 · part 1 of 4 · §1

- [Intro to Discrete Math - Welcome to the Course!](https://www.youtube.com/watch?v=rdXw7Ps9vxc) — Dr. Trefor Bazett · 6 min
- [Intro to Sets \| Examples, Notation & Properties](https://www.youtube.com/watch?v=B1v2-nGXNzs) — Dr. Trefor Bazett · 7 min
- [Set-Roster vs Set-Builder notation](https://www.youtube.com/watch?v=aTlR03t1dTQ) — Dr. Trefor Bazett · 5 min
- [The Empty Set & Vacuous Truth](https://www.youtube.com/watch?v=GqvX4Fi0jbM) — Dr. Trefor Bazett · 4 min
- [Cartesian Product of Two Sets A x B](https://www.youtube.com/watch?v=ufjEv-5nmcA) — Dr. Trefor Bazett · 7 min
- [Relations between two sets \| Definition + First Examples](https://www.youtube.com/watch?v=0dzNlrNJYdc) — Dr. Trefor Bazett · 7 min
- [The intuitive idea of a function](https://www.youtube.com/watch?v=G8qvOZ9DE3c) — Dr. Trefor Bazett · 6 min
- [Formal Definition of a Function using the Cartesian Product](https://www.youtube.com/watch?v=-a5FaFp87N4) — Dr. Trefor Bazett · 6 min
- [Example: Is this relation a function?](https://www.youtube.com/watch?v=b_sxTCjruJE) — Dr. Trefor Bazett · 5 min
- [Intro to Logical Statements](https://www.youtube.com/watch?v=q2eyZZK-OIk) — Dr. Trefor Bazett · 6 min
- [Intro to Truth Tables \| Negation, Conjunction, and Disjunction](https://www.youtube.com/watch?v=7mulE-zramc) — Dr. Trefor Bazett · 6 min
- [Truth Table Example: ~p V ~q](https://www.youtube.com/watch?v=LNSfM86I8is) — Dr. Trefor Bazett · 3 min
- [Logical Equivalence of Two Statements](https://www.youtube.com/watch?v=U2zPxuj8mnI) — Dr. Trefor Bazett · 4 min
- [Tautologies and Contradictions](https://www.youtube.com/watch?v=Ji2vr-9duPI) — Dr. Trefor Bazett · 4 min
- [3 Ways to Show a Logical Equivalence \| Ex: DeMorgan's Laws](https://www.youtube.com/watch?v=93CxSLi89Ok) — Dr. Trefor Bazett · 5 min
- [Conditional Statements: if p then q](https://www.youtube.com/watch?v=F3544ZyO-eU) — Dr. Trefor Bazett · 7 min
- [Vacuously True Statements](https://www.youtube.com/watch?v=AQ0f4rsbsrQ) — Dr. Trefor Bazett · 2 min
- [Negating a Conditional Statement](https://www.youtube.com/watch?v=j7qVcc6X8g4) — Dr. Trefor Bazett · 3 min
- [Contrapositive of a Conditional Statement](https://www.youtube.com/watch?v=h83bzYAfgrM) — Dr. Trefor Bazett · 5 min
- [The converse and inverse of a conditional statement](https://www.youtube.com/watch?v=BNhp6LXncI0) — Dr. Trefor Bazett · 5 min
- [Biconditional Statements \| "if and only if"](https://www.youtube.com/watch?v=oHijygNdx_8) — Dr. Trefor Bazett · 3 min
- [Logical Arguments - Modus Ponens & Modus Tollens](https://www.youtube.com/watch?v=NTSZMdGlo4g) — Dr. Trefor Bazett · 9 min
- [Logical Argument Forms: Generalizations, Specialization, Contradiction](https://www.youtube.com/watch?v=pHWaxuyfK2s) — Dr. Trefor Bazett · 3 min
- [Analyzing an argument for validity](https://www.youtube.com/watch?v=ON7yAw6W9VY) — Dr. Trefor Bazett · 2 min
- [Predicates and their Truth Sets](https://www.youtube.com/watch?v=9MPA_LUmmoo) — Dr. Trefor Bazett · 6 min
- [Universal and Existential Quantifiers, ∀ "For All" and ∃ "There Exists"](https://www.youtube.com/watch?v=GJpezCUMOxA) — Dr. Trefor Bazett · 10 min
- [Negating Universal and Existential Quantifiers](https://www.youtube.com/watch?v=q1rKFGSiZE8) — Dr. Trefor Bazett · 8 min

*2 h 25 min of video this week (≈ 1 h 56 min at 1.25×)*

- **Do:** Write 10 sets in roster and set-builder notation; compute A × B, A ∪ B, A ∩ B for small sets; decide which of 5 relations are functions. Build truth tables for p → q and ¬(p ∧ q) and check De Morgan's laws.

<a id="week-6"></a>

#### Week 6 · part 2 of 4 · §1

- [Negating Logical Statements with Multiple Quantifiers](https://www.youtube.com/watch?v=jLVKV5LJjaw) — Dr. Trefor Bazett · 9 min
- [Universal Conditionals P(x) implies Q(x)](https://www.youtube.com/watch?v=4XrfeNIGUKM) — Dr. Trefor Bazett · 3 min
- [Necessary and Sufficient Conditions](https://www.youtube.com/watch?v=KCMGWRoPuMY) — Dr. Trefor Bazett · 8 min
- [Formal Definitions in Math \| Ex: Even & Odd Integers](https://www.youtube.com/watch?v=dlKcfGu-WpI) — Dr. Trefor Bazett · 3 min
- [How to Prove Math Theorems \| 1st Ex: Even + Odd = Odd](https://www.youtube.com/watch?v=L74bnJWdHDo) — Dr. Trefor Bazett · 9 min
- [Step-By-Step Guide to Proofs \| Ex: product of two evens is even](https://www.youtube.com/watch?v=oqTg3D_jZWo) — Dr. Trefor Bazett · 19 min
- [Rational Numbers \| Definition + First Proof](https://www.youtube.com/watch?v=JL2DXGFO8S8) — Dr. Trefor Bazett · 7 min
- [Proving that divisibility is transitive](https://www.youtube.com/watch?v=F78_7Lv-7vM) — Dr. Trefor Bazett · 11 min
- [Disproving implications with Counterexamples](https://www.youtube.com/watch?v=TcfVpnRRAvk) — Dr. Trefor Bazett · 8 min
- [Proof by Division Into Cases](https://www.youtube.com/watch?v=2A-EaY78bwc) — Dr. Trefor Bazett · 6 min
- [Proof by Contradiction \| Method & First Example](https://www.youtube.com/watch?v=huGWXh4l1M0) — Dr. Trefor Bazett · 9 min
- [Proof by Contrapositive \| Method & First Example](https://www.youtube.com/watch?v=0YqZIHFmVzg) — Dr. Trefor Bazett · 4 min
- [Quotient-Remainder Theorem and Modular Arithmetic](https://www.youtube.com/watch?v=jCUOhbk1O_o) — Dr. Trefor Bazett · 10 min
- [Proof: There are infinitely many primes numbers](https://www.youtube.com/watch?v=inUkhh8-h-I) — Dr. Trefor Bazett · 7 min
- [Introduction to sequences](https://www.youtube.com/watch?v=VG9ft4_dK24) — Dr. Trefor Bazett · 6 min
- [The formal definition of a sequence.](https://www.youtube.com/watch?v=3kezO88rEvE) — Dr. Trefor Bazett · 4 min
- [The sum and product of finite sequences](https://www.youtube.com/watch?v=q7jHR9ar1Fo) — Dr. Trefor Bazett · 9 min
- [Intro to Mathematical Induction](https://www.youtube.com/watch?v=GdM_iA1Zek4) — Dr. Trefor Bazett · 12 min

*2 h 23 min of video this week (≈ 1 h 54 min at 1.25×)*

- **Do:** Write three short proofs: a direct proof (the sum of two even numbers is even), a proof by contrapositive and a disproof by counterexample.

<a id="week-7"></a>

#### Week 7 · part 3 of 4 · §1

- [Induction Proofs Involving Inequalities.](https://www.youtube.com/watch?v=L5iCGi3dW-Y) — Dr. Trefor Bazett · 7 min
- [Strong Induction // Intro and Full Example](https://www.youtube.com/watch?v=rfA0h9udl7E) — Dr. Trefor Bazett · 10 min
- [Recursive Sequences](https://www.youtube.com/watch?v=0OcUAjOXmFc) — Dr. Trefor Bazett · 8 min
- [The Miraculous Fibonacci Sequence](https://www.youtube.com/watch?v=qmm9GPhA1MY) — Dr. Trefor Bazett · 6 min
- [Prove A is a subset of B with the ELEMENT METHOD](https://www.youtube.com/watch?v=3qzykhjtQzU) — Dr. Trefor Bazett · 7 min
- [Proving equalities of sets using the element method](https://www.youtube.com/watch?v=oSV4qwO_kNY) — Dr. Trefor Bazett · 3 min
- [The union of two sets](https://www.youtube.com/watch?v=EF3m9bSbtdI) — Dr. Trefor Bazett · 5 min
- [The Intersection of Two Sets](https://www.youtube.com/watch?v=zEvQTK17xzY) — Dr. Trefor Bazett · 6 min
- [Universes and Complements in Set Theory](https://www.youtube.com/watch?v=G4NLidjwbEA) — Dr. Trefor Bazett · 3 min
- [Using the Element Method to prove a Set Containment w/ Modus Tollens](https://www.youtube.com/watch?v=CKuV0WxNVUU) — Dr. Trefor Bazett · 4 min
- [Power Sets and the Cardinality of the Continuum](https://www.youtube.com/watch?v=-P1zMabaQi8) — Dr. Trefor Bazett · 15 min
- [Relations and their Inverses](https://www.youtube.com/watch?v=cQiyDUiIcOQ) — Dr. Trefor Bazett · 3 min
- [Reflexive, Symmetric, and Transitive Relations on a Set](https://www.youtube.com/watch?v=q0xN_N7l_Kw) — Dr. Trefor Bazett · 7 min
- [Equivalence Relations - Reflexive, Symmetric, and Transitive](https://www.youtube.com/watch?v=T6RUxvJR8i4) — Dr. Trefor Bazett · 5 min
- [You need to check EVERY spot for reflexivity, symmetry, and transitivity](https://www.youtube.com/watch?v=TctNssYMXJE) — Dr. Trefor Bazett · 4 min
- [Introduction to probability // Events, Sample Space, Formula, Independence](https://www.youtube.com/watch?v=4wV9xGJXFjg) — Dr. Trefor Bazett · 9 min
- [Example: Computing Probabilities using P(E)=N(E)/N(S)](https://www.youtube.com/watch?v=NBy1j5PZfjk) — Dr. Trefor Bazett · 2 min
- [What is the probability of guessing a 4 digit pin code?](https://www.youtube.com/watch?v=RQPLqE2EQe4) — Dr. Trefor Bazett · 6 min
- [Counting with Triple Intersections // Example & Formula](https://www.youtube.com/watch?v=41TcebW7-4c) — Dr. Trefor Bazett · 11 min
- [Permutations: How many ways to rearrange the letters in a word?](https://www.youtube.com/watch?v=a7X8N1h0yWg) — Dr. Trefor Bazett · 7 min
- [The summation rule for disjoint unions](https://www.youtube.com/watch?v=gLfpNYg9Hyk) — Dr. Trefor Bazett · 6 min
- [Counting formula for two intersecting sets: N(A union B)=N(A)+N(B)-N(A intersect B)](https://www.youtube.com/watch?v=U_kOuvs6zcw) — Dr. Trefor Bazett · 8 min
- [Combinations Formula: Counting the number of ways to choose r items from n items.](https://www.youtube.com/watch?v=6KYp4zjqT6s) — Dr. Trefor Bazett · 7 min

*2 h 26 min of video this week (≈ 1 h 57 min at 1.25×)*

- **Do:** Prove 1 + 2 + … + n = n(n+1)/2 and 2ⁿ > n by induction; prove one set identity by the element method.

<a id="week-8"></a>

#### Week 8 · part 4 of 4 · §1

- [How many ways are there to reorder the word MISSISSIPPI? // Choose Formula Example](https://www.youtube.com/watch?v=je6xyt2UZCw) — Dr. Trefor Bazett · 7 min
- [Counting and Probability Walkthrough](https://www.youtube.com/watch?v=LtgT1cuUkP8) — Dr. Trefor Bazett · 17 min
- [Intro to Conditional Probability](https://www.youtube.com/watch?v=ibINrxJLvlM) — Dr. Trefor Bazett · 6 min
- [Two Conditional Probability Examples (what's the difference???)](https://www.youtube.com/watch?v=OYT0AcuLXu8) — Dr. Trefor Bazett · 6 min
- [Conditional Probability With Tables \| Chance of an Orange M&M???](https://www.youtube.com/watch?v=nz-ADHZrYxk) — Dr. Trefor Bazett · 10 min
- [Bayes' Theorem - The Simplest Case](https://www.youtube.com/watch?v=XQoLVl31ZfQ) — Dr. Trefor Bazett · 6 min
- [Bayes' Theorem Example: Surprising False Positives](https://www.youtube.com/watch?v=HaYbxQC61pw) — Dr. Trefor Bazett · 13 min
- [Bayes' Theorem - Example: A disjoint union](https://www.youtube.com/watch?v=k6Dw0on6NtM) — Dr. Trefor Bazett · 9 min
- [IS CHESS A GAME OF CHANCE? Classical vs Frequentist vs Bayesian Probability](https://www.youtube.com/watch?v=dejy4PPCFHY) — Dr. Trefor Bazett · 13 min
- [Intro to Markov Chains & Transition Diagrams](https://www.youtube.com/watch?v=rHdX3ANxofs) — Dr. Trefor Bazett · 11 min
- [Markov Chains & Transition Matrices](https://www.youtube.com/watch?v=1GKtfgwf3ig) — Dr. Trefor Bazett · 7 min
- [Intro to Linear Programming](https://www.youtube.com/watch?v=K7TL5NMlKIk) — Dr. Trefor Bazett · 14 min
- [Intro to Graph Theory \| Definitions & Ex: 7 Bridges of Konigsberg](https://www.youtube.com/watch?v=C7YrMRdLkqo) — Dr. Trefor Bazett · 6 min
- [Properties in Graph Theory: Complete, Connected, Subgraph, Induced Subgraph](https://www.youtube.com/watch?v=gC0RNpD2P1Y) — Dr. Trefor Bazett · 4 min
- [Degree of Vertices \| Definition, Theorem & Example \| Graph Theory](https://www.youtube.com/watch?v=WTNBNSUhSTY) — Dr. Trefor Bazett · 5 min
- [Euler Paths & the 7 Bridges of Konigsberg \| Graph Theory](https://www.youtube.com/watch?v=dSK5jTEe-AM) — Dr. Trefor Bazett · 6 min
- [The End of Discrete Math - Congrats! Some final thoughts...](https://www.youtube.com/watch?v=L_n6zn_CRrU) — Dr. Trefor Bazett · 4 min

*2 h 25 min of video this week (≈ 1 h 56 min at 1.25×)*

- **Do:** Solve 15 counting problems (permutations, combinations, the MISSISSIPPI kind) and 5 Bayes' theorem problems, including the false-positive medical test.

<a id="phase-py"></a>

## Python programming & the developer toolkit

*Part 2 · Programming · §6 (+ Linux, Bash, Git from §29) · weeks 9–23 (15 weeks)*

**Deliverable:** You write clean, tested Python with classes, generators, decorators, type hints and async code; you live in the terminal and Git; you use the scientific Python stack.

Harvard’s CS50P is the spine. The command line, Bash and Git (listed under §29) are moved here because you need them from the first project onward.

### Python with Harvard CS50P (+ the advanced features) — weeks 9–16 (§6)

- [CS50P problem sets](https://cs50.harvard.edu/python/)
- [Official Python tutorial](https://docs.python.org/3/tutorial/)

<a id="week-9"></a>

#### Week 9 · part 1 of 8 · §6

- [Introduction](https://www.youtube.com/watch?v=OvKCESUCWII) — Harvard CS50P · 4 min
- [Lecture 0 - Functions, Variables](https://www.youtube.com/watch?v=JP7ITIXGpHk) — Harvard CS50P · 1 h 46 min
- [Lecture 1 - Conditionals](https://www.youtube.com/watch?v=_b6NgY_pMdw) — Harvard CS50P · 28 min · watch 0:00 → 28:00

*2 h 18 min of video this week (≈ 1 h 50 min at 1.25×)*

- **Do:** Install Python and VS Code (or use the free cs50.dev online editor). Do CS50P Problem Set 0.

<a id="week-10"></a>

#### Week 10 · part 2 of 8 · §6

- [Lecture 1 - Conditionals](https://www.youtube.com/watch?v=_b6NgY_pMdw&t=1680s) — Harvard CS50P · 28 min · watch 28:00 → 56:08
- [Lecture 2 - Loops](https://www.youtube.com/watch?v=-7xg8pGcP6w) — Harvard CS50P · 1 h 21 min
- [Python Tutorial for Beginners 4: Lists, Tuples, and Sets](https://www.youtube.com/watch?v=W8KRzm-HUcc) — NA · 29 min

*2 h 18 min of video this week (≈ 1 h 50 min at 1.25×)*

- **Do:** Do CS50P Problem Sets 1 and 2. Practise list slicing, tuples, sets and dictionaries in the Python shell.

<a id="week-11"></a>

#### Week 11 · part 3 of 8 · §6

- [5 Simple Steps for Solving Any Recursive Problem](https://www.youtube.com/watch?v=ngCos392W4w) — Reducible · 21 min
- [Lecture 3 - Exceptions](https://www.youtube.com/watch?v=LW7g1169v7w) — Harvard CS50P · 45 min
- [Lecture 4 - Libraries](https://www.youtube.com/watch?v=MztLZWibctI) — Harvard CS50P · 1 h 17 min

*2 h 23 min of video this week (≈ 1 h 55 min at 1.25×)*

- **Do:** Do CS50P Problem Sets 3 and 4.
- **Do:** Write recursive functions for factorial, Fibonacci and flattening a nested list.

<a id="week-12"></a>

#### Week 12 · part 4 of 8 · §6

- [Lecture 5 - Unit Tests](https://www.youtube.com/watch?v=tIrcxwLqzjQ) — Harvard CS50P · 51 min
- [python debugger crash course: pdb / breakpoint (beginner - intermediate) anthony explains #097](https://www.youtube.com/watch?v=0LPuG825eAk) — anthonywritescode · 15 min
- [Lecture 6 - File I/O](https://www.youtube.com/watch?v=KD-Yoel6EVQ) — Harvard CS50P · 1 h 32 min

*2 h 38 min of video this week (≈ 2 h 7 min at 1.25×)*

- **Do:** Do CS50P Problem Sets 5 and 6.
- **Do:** Find a bug in one of your programs by stepping through it with breakpoint().

<a id="week-13"></a>

#### Week 13 · part 5 of 8 · §6

- [Lecture 7 - Regular Expressions](https://www.youtube.com/watch?v=hy3sd9MOAcc) — Harvard CS50P · 2 h 5 min
- [Lecture 8 - Object-Oriented Programming](https://www.youtube.com/watch?v=e4fwY9ZsxPw) — Harvard CS50P · 42 min · watch 0:00 → 42:00

*2 h 47 min of video this week (≈ 2 h 14 min at 1.25×)*

- **Do:** Do CS50P Problem Set 7 (regular expressions); test your patterns on regex101.com.

<a id="week-14"></a>

#### Week 14 · part 6 of 8 · §6

- [Lecture 8 - Object-Oriented Programming](https://www.youtube.com/watch?v=e4fwY9ZsxPw&t=2520s) — Harvard CS50P · 2 h 6 min · watch 42:00 → 2:47:42
- [Lecture 9 - Et Cetera](https://www.youtube.com/watch?v=6pgodt1mezg) — Harvard CS50P · 37 min · watch 0:00 → 37:00

*2 h 43 min of video this week (≈ 2 h 10 min at 1.25×)*

- **Do:** Do CS50P Problem Set 8: classes with __init__, __str__, @property, class methods and inheritance.

<a id="week-15"></a>

#### Week 15 · part 7 of 8 · §6

- [Lecture 9 - Et Cetera](https://www.youtube.com/watch?v=6pgodt1mezg&t=2220s) — Harvard CS50P · 1 h 52 min · watch 37:00 → 2:29:04
- [Python Tutorial: Iterators and Iterables - What Are They and How Do They Work?](https://www.youtube.com/watch?v=jTYiNjvnHZY) — Corey Schafer · 23 min
- [Python Tutorial: Generators - How to use them and the benefits you receive](https://www.youtube.com/watch?v=bD05uGo_sVI) — Corey Schafer · 11 min

*2 h 26 min of video this week (≈ 1 h 57 min at 1.25×)*

- **Do:** Do CS50P Problem Set 9.
- **Do:** Write a generator that yields batches from a list, and an iterator class of your own.

<a id="week-16"></a>

#### Week 16 · part 8 of 8 · §6

- [Python Tutorial: Decorators - Dynamically Alter The Functionality Of Your Functions](https://www.youtube.com/watch?v=FsAPt_9Bf3U) — Corey Schafer · 30 min
- [Python Tutorial: Type Hints - From Basic Annotations to Advanced Generics](https://www.youtube.com/watch?v=RwH2UzC2rIo) — Corey Schafer · 41 min
- [Python Tutorial: VENV (Mac & Linux) - How to Use Virtual Environments with the Built-In venv Module](https://www.youtube.com/watch?v=Kg1Yvry_Ydk) — NA · 14 min
- [Python Tutorial: UV - A Faster, All-in-One Package Manager to Replace Pip and Venv](https://www.youtube.com/watch?v=AMdG7IjgSPM) — Corey Schafer · 27 min
- [Python Requests Tutorial: Request Web Pages, Download Images, POST Data, Read JSON, and More](https://www.youtube.com/watch?v=tb8gHvYlCFs) — NA · 25 min
- [Intro to async Python \| Writing a Web Crawler](https://www.youtube.com/watch?v=ftmdDlwMwwQ) — mCoding · 14 min

*2 h 32 min of video this week (≈ 2 h 2 min at 1.25×)*

- **Do:** Write a @timer decorator; add type hints to one program and check it with mypy; create a project with uv; download 3 web pages at once with asyncio and httpx.
- **Do:** CS50P final project: a command-line tool of your own with pytest tests.

### The shell, Bash scripting, Git & debugging (MIT Missing Semester) — weeks 17–18 (§29)

- [Missing Semester lecture notes & exercises](https://missing.csail.mit.edu/)
- [Pro Git book (free)](https://git-scm.com/book/en/v2)

<a id="week-17"></a>

#### Week 17 · part 1 of 2 · §29

- [Lecture 1: Course Overview + Introduction to the Shell](https://www.youtube.com/watch?v=MSgoeuMqUmU) — MIT Missing Semester · 1 h 15 min
- [Lecture 2: Command-line Environment](https://www.youtube.com/watch?v=ccBGsPedE9Q) — MIT Missing Semester · 1 h 6 min
- [Lecture 2: Shell Tools and Scripting (2020)](https://www.youtube.com/watch?v=kgII-YWo3Zw) — MIT Missing Semester · 24 min · watch 0:00 → 24:00

*2 h 45 min of video this week (≈ 2 h 12 min at 1.25×)*

- **Do:** Do the exercises for the shell, command-line environment and shell-scripting lectures. Write a Bash script that renames every .txt file in a folder with today's date.

<a id="week-18"></a>

#### Week 18 · part 2 of 2 · §29

- [Lecture 2: Shell Tools and Scripting (2020)](https://www.youtube.com/watch?v=kgII-YWo3Zw&t=1440s) — MIT Missing Semester · 25 min · watch 24:00 → 48:56
- [Lecture 4: Debugging and Profiling](https://www.youtube.com/watch?v=8VYT9TcUmKs) — MIT Missing Semester · 1 h 13 min
- [Lecture 5: Version Control and Git](https://www.youtube.com/watch?v=9K8lB61dl3Y) — MIT Missing Semester · 1 h 10 min

*2 h 48 min of video this week (≈ 2 h 14 min at 1.25×)*

- **Do:** Do the debugging, profiling and Git exercises. Put your CS50P projects in a GitHub repository with a README; practise branch, merge and rebase.

### Jupyter, NumPy, Pandas, Matplotlib, Seaborn, SciPy & SymPy — weeks 19–23 (§6)

- [NumPy for absolute beginners](https://numpy.org/doc/stable/user/absolute_beginners.html)
- [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
- [Kaggle Learn: Pandas & data visualisation](https://www.kaggle.com/learn)

<a id="week-19"></a>

#### Week 19 · part 1 of 5 · §6

- [Jupyter Notebook Tutorial: Introduction, Setup, and Walkthrough](https://www.youtube.com/watch?v=HW29067qVWk) — Corey Schafer · 30 min
- [Python NumPy Tutorial for Beginners](https://www.youtube.com/watch?v=QUT1VHiLmmI) — freeCodeCamp.org · 58 min
- [Python Pandas Tutorial (Part 1): Getting Started with Data Analysis - Installation and Loading Data](https://www.youtube.com/watch?v=ZyhVh-qRZPA) — Corey Schafer · 23 min
- [Python Pandas Tutorial (Part 2): DataFrame and Series Basics - Selecting Rows and Columns](https://www.youtube.com/watch?v=zmdjNSmRXF4) — Corey Schafer · 34 min

*2 h 25 min of video this week (≈ 1 h 56 min at 1.25×)*

- **Do:** In Jupyter: create, reshape, slice and broadcast NumPy arrays; replace a Python loop with a vectorised version and time both. Load a CSV with Pandas.

<a id="week-20"></a>

#### Week 20 · part 2 of 5 · §6

- [Python Pandas Tutorial (Part 3): Indexes - How to Set, Reset, and Use Indexes](https://www.youtube.com/watch?v=W9XjRYFkkyw) — Corey Schafer · 17 min
- [Python Pandas Tutorial (Part 4): Filtering - Using Conditionals to Filter Rows and Columns](https://www.youtube.com/watch?v=Lw2rlcxScZY) — Corey Schafer · 23 min
- [Python Pandas Tutorial (Part 5): Updating Rows and Columns - Modifying Data Within DataFrames](https://www.youtube.com/watch?v=DCDe29sIKcE) — Corey Schafer · 40 min
- [Python Pandas Tutorial (Part 8): Grouping and Aggregating - Analyzing and Exploring Your Data](https://www.youtube.com/watch?v=txMdrV1Ut64) — Corey Schafer · 49 min

*2 h 10 min of video this week (≈ 1 h 44 min at 1.25×)*

- **Do:** Answer 10 questions about the Titanic dataset (Kaggle) using Pandas indexing, filters and groupby.

<a id="week-21"></a>

#### Week 21 · part 3 of 5 · §6

- [Python Pandas Tutorial (Part 9): Cleaning Data - Casting Datatypes and Handling Missing Values](https://www.youtube.com/watch?v=KdmPHEnPJPs) — Corey Schafer · 32 min
- [Matplotlib Tutorial (Part 1): Creating and Customizing Our First Plots](https://www.youtube.com/watch?v=UO98lJQ3QGI) — Corey Schafer · 35 min
- [Matplotlib Tutorial (Part 2): Bar Charts and Analyzing Data from CSVs](https://www.youtube.com/watch?v=nKxLfUrkLE8) — Corey Schafer · 34 min
- [Matplotlib Tutorial (Part 6): Histograms](https://www.youtube.com/watch?v=XDv6T4a0RNc) — Corey Schafer · 17 min

*1 h 58 min of video this week (≈ 1 h 34 min at 1.25×)*

- **Do:** Clean a messy dataset (missing values, wrong types, duplicates); draw line, bar and histogram charts.

<a id="week-22"></a>

#### Week 22 · part 4 of 5 · §6

- [Matplotlib Tutorial (Part 7): Scatter Plots](https://www.youtube.com/watch?v=zZZ_RCwp49g) — Corey Schafer · 21 min
- [Matplotlib Tutorial (Part 10): Subplots](https://www.youtube.com/watch?v=XFZRVnP-MTU) — Corey Schafer · 21 min
- [Seaborn Tutorial : Seaborn Full Course](https://www.youtube.com/watch?v=6GUZXDef2U0) — Derek Banas · 1 h
- [SciPy Tutorial: For Physicists, Engineers, and Mathematicians](https://www.youtube.com/watch?v=jmX4FOUEfgU) — Mr. P Solver · 31 min · watch 0:00 → 31:00

*2 h 13 min of video this week (≈ 1 h 47 min at 1.25×)*

- **Do:** Make a 2×2 subplot figure and a Seaborn pairplot; minimise a simple function with scipy.optimize.minimize.

<a id="week-23"></a>

#### Week 23 · part 5 of 5 · §6

- [SciPy Tutorial: For Physicists, Engineers, and Mathematicians](https://www.youtube.com/watch?v=jmX4FOUEfgU&t=1860s) — Mr. P Solver · 1 h 2 min · watch 31:00 → 1:33:29
- [SymPy Tutorial (2022): For Physicists, Engineers, and Mathematicians](https://www.youtube.com/watch?v=1yBPEPhq54M) — Mr. P Solver · 1 h 8 min

*2 h 10 min of video this week (≈ 1 h 44 min at 1.25×)*

- **Do:** Use scipy.integrate, scipy.stats and scipy.linalg on small examples; differentiate, integrate and solve equations with SymPy.
- **Do:** Mini-project: an exploratory-analysis notebook on a Kaggle dataset, pushed to GitHub.

<a id="phase-la"></a>

## Linear algebra

*Part 1 · Mathematics · §2 · weeks 24–32 (9 weeks)*

**Deliverable:** You can compute and explain matrix products, rank, inverses, eigenvectors, projections, SVD and PCA — and see them in NumPy.

3Blue1Brown first for pictures, then Gilbert Strang’s MIT 18.06 for the real course, then SVD/PCA with Steve Brunton. Strang’s problem sets are on MIT OpenCourseWare.

### Linear algebra: 3Blue1Brown, then MIT 18.06 with Gilbert Strang — weeks 24–31 (§2)

- [MIT 18.06 on OpenCourseWare (problem sets & exams)](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)
- [Mathematics for Machine Learning (free book)](https://mml-book.github.io/)

<a id="week-24"></a>

#### Week 24 · part 1 of 8 · §2

- [Vectors](https://www.youtube.com/watch?v=fNk_zzaMoSs) — 3Blue1Brown · 10 min
- [Linear combinations, span, and basis vectors](https://www.youtube.com/watch?v=k7RM-ot2NWY) — 3Blue1Brown · 10 min
- [Linear transformations and matrices](https://www.youtube.com/watch?v=kYB8IZa5AuE) — 3Blue1Brown · 11 min
- [Matrix multiplication as composition](https://www.youtube.com/watch?v=XkY2DOUCWMU) — 3Blue1Brown · 10 min
- [Three-dimensional linear transformations](https://www.youtube.com/watch?v=rHLEWRxRGiM) — 3Blue1Brown · 5 min
- [The determinant](https://www.youtube.com/watch?v=Ip3X9LOh2dk) — 3Blue1Brown · 10 min
- [Inverse matrices, column space and null space](https://www.youtube.com/watch?v=uQhTuRlWMxw) — 3Blue1Brown · 12 min
- [Nonsquare matrices as transformations between dimensions](https://www.youtube.com/watch?v=v8VSDg_WQlA) — 3Blue1Brown · 4 min
- [Dot products and duality](https://www.youtube.com/watch?v=LyGKycYT2v0) — 3Blue1Brown · 14 min
- [Cross products](https://www.youtube.com/watch?v=eu6i7WJeinw) — 3Blue1Brown · 9 min
- [Cross products in the light of linear transformations](https://www.youtube.com/watch?v=BaM7OCEm3G0) — 3Blue1Brown · 13 min
- [Cramer's rule, explained geometrically](https://www.youtube.com/watch?v=jBsC34PxzoM) — 3Blue1Brown · 12 min
- [Change of basis](https://www.youtube.com/watch?v=P2LTAUO1TdA) — 3Blue1Brown · 13 min
- [Eigenvectors and eigenvalues](https://www.youtube.com/watch?v=PFDu9oVAE-g) — 3Blue1Brown · 17 min
- [A quick trick for computing eigenvalues](https://www.youtube.com/watch?v=e50Bj7jn9IQ) — 3Blue1Brown · 13 min

*2 h 44 min of video this week (≈ 2 h 11 min at 1.25×)*

- **Do:** After each 3Blue1Brown chapter, compute one example by hand and check it in NumPy (np.dot, np.cross, np.linalg.det, np.linalg.inv, np.linalg.eig).

<a id="week-25"></a>

#### Week 25 · part 2 of 8 · §2

- [Abstract vector spaces](https://www.youtube.com/watch?v=TgKwz5Ikpc8) — 3Blue1Brown · 17 min
- [What's a Tensor?](https://www.youtube.com/watch?v=f5liqUk0ZTw) — Dan Fleisch · 12 min
- [1. The Geometry of Linear Equations](https://www.youtube.com/watch?v=J7DzL2_Na80) — MIT 18.06 · Gilbert Strang · 40 min
- [2. Elimination with Matrices.](https://www.youtube.com/watch?v=QVKj3LADCnA) — MIT 18.06 · Gilbert Strang · 48 min
- [3. Multiplication and Inverse Matrices](https://www.youtube.com/watch?v=FX4C-JpTFgY) — MIT 18.06 · Gilbert Strang · 47 min

*2 h 43 min of video this week (≈ 2 h 11 min at 1.25×)*

- **Do:** Start the MIT 18.06 problem sets. Implement Gaussian elimination in NumPy and compare with np.linalg.solve.

<a id="week-26"></a>

#### Week 26 · part 3 of 8 · §2

- [4. Factorization into A = LU](https://www.youtube.com/watch?v=MsIvs_6vC38) — MIT 18.06 · Gilbert Strang · 48 min
- [5. Transposes, Permutations, Spaces R^n](https://www.youtube.com/watch?v=JibVXBElKL0) — MIT 18.06 · Gilbert Strang · 48 min
- [6. Column Space and Nullspace](https://www.youtube.com/watch?v=8o5Cmfpeo6g) — MIT 18.06 · Gilbert Strang · 46 min

*2 h 22 min of video this week (≈ 1 h 53 min at 1.25×)*

- **Do:** Do the 18.06 problems on LU and column spaces. Implement LU decomposition without pivoting and check it against scipy.linalg.lu.

<a id="week-27"></a>

#### Week 27 · part 4 of 8 · §2

- [7. Solving Ax = 0: Pivot Variables, Special Solutions](https://www.youtube.com/watch?v=VqP2tREMvt0) — MIT 18.06 · Gilbert Strang · 43 min
- [8. Solving Ax = b: Row Reduced Form R](https://www.youtube.com/watch?v=9Q1q7s1jTzU) — MIT 18.06 · Gilbert Strang · 47 min
- [9. Independence, Basis, and Dimension](https://www.youtube.com/watch?v=yjBerM5jWsc) — MIT 18.06 · Gilbert Strang · 50 min

*2 h 21 min of video this week (≈ 1 h 53 min at 1.25×)*

- **Do:** Find the rank, null space and complete solution of 3 matrices by hand; check with SymPy's rref().

<a id="week-28"></a>

#### Week 28 · part 5 of 8 · §2

- [10. The Four Fundamental Subspaces](https://www.youtube.com/watch?v=nHlE7EgJFds) — MIT 18.06 · Gilbert Strang · 49 min
- [14. Orthogonal Vectors and Subspaces](https://www.youtube.com/watch?v=YzZUIYRCE38) — MIT 18.06 · Gilbert Strang · 50 min
- [15. Projections onto Subspaces](https://www.youtube.com/watch?v=Y_Ac6KiQ1t0) — MIT 18.06 · Gilbert Strang · 49 min

*2 h 28 min of video this week (≈ 1 h 58 min at 1.25×)*

- **Do:** Project a vector onto a line and onto a plane; verify that the projection matrix satisfies P² = P and Pᵀ = P.

<a id="week-29"></a>

#### Week 29 · part 6 of 8 · §2

- [16. Projection Matrices and Least Squares](https://www.youtube.com/watch?v=osh80YCg_GM) — MIT 18.06 · Gilbert Strang · 48 min
- [17. Orthogonal Matrices and Gram-Schmidt](https://www.youtube.com/watch?v=0MtwqhIwdrI) — MIT 18.06 · Gilbert Strang · 49 min
- [18. Properties of Determinants](https://www.youtube.com/watch?v=srxexLishgY) — MIT 18.06 · Gilbert Strang · 49 min

*2 h 26 min of video this week (≈ 1 h 57 min at 1.25×)*

- **Do:** Fit a line to 20 noisy points with the normal equations; implement Gram–Schmidt and compare with np.linalg.qr.

<a id="week-30"></a>

#### Week 30 · part 7 of 8 · §2

- [21. Eigenvalues and Eigenvectors](https://www.youtube.com/watch?v=cdZnhQjJu4I) — MIT 18.06 · Gilbert Strang · 51 min
- [22. Diagonalization and Powers of A](https://www.youtube.com/watch?v=13r9QY6cmjc) — MIT 18.06 · Gilbert Strang · 52 min
- [25. Symmetric Matrices and Positive Definiteness](https://www.youtube.com/watch?v=UCc9q_cAhho) — MIT 18.06 · Gilbert Strang · 44 min

*2 h 27 min of video this week (≈ 1 h 58 min at 1.25×)*

- **Do:** Compute A¹⁰⁰ by diagonalisation; find the largest eigenvalue of a matrix by power iteration.

<a id="week-31"></a>

#### Week 31 · part 8 of 8 · §2

- [27. Positive Definite Matrices and Minima](https://www.youtube.com/watch?v=vF7eyJ2g3kU) — MIT 18.06 · Gilbert Strang · 51 min
- [29. Singular Value Decomposition](https://www.youtube.com/watch?v=TX_vooSnhm8) — MIT 18.06 · Gilbert Strang · 40 min
- [30. Linear Transformations and Their Matrices](https://www.youtube.com/watch?v=Ts3o2I8_Mxc) — MIT 18.06 · Gilbert Strang · 49 min

*2 h 21 min of video this week (≈ 1 h 52 min at 1.25×)*

- **Do:** Test positive-definiteness with eigenvalues and with a Cholesky factorisation; compute the SVD of a 2×2 matrix by hand and check it with NumPy.

### SVD & PCA — weeks 32–32 (§2)

<a id="week-32"></a>

#### Week 32 · part 1 of 1 · §2

- [Singular Value Decomposition (SVD): Overview](https://www.youtube.com/watch?v=gXbThCXjZFM) — Steve Brunton · 7 min
- [Singular Value Decomposition (SVD): Mathematical Overview](https://www.youtube.com/watch?v=nbBvuuNVfco) — Steve Brunton · 13 min
- [Singular Value Decomposition (SVD): Matrix Approximation](https://www.youtube.com/watch?v=xy3QyyhiuY4) — Steve Brunton · 15 min
- [Singular Value Decomposition (SVD): Dominant Correlations](https://www.youtube.com/watch?v=WmDnaoY2Ivs) — Steve Brunton · 11 min
- [Principal Component Analysis (PCA)](https://www.youtube.com/watch?v=fkf4IBRSeEc) — Steve Brunton · 14 min
- [Principal Component Analysis (PCA) 1 \[Python\]](https://www.youtube.com/watch?v=Oi4SJqJIL2E) — Steve Brunton · 8 min
- [Principal Component Analysis (PCA) 2 \[Python\]](https://www.youtube.com/watch?v=fu7uXxZMzC8) — Steve Brunton · 8 min
- [StatQuest: Principal Component Analysis (PCA), Step-by-Step](https://www.youtube.com/watch?v=FgakZw6K1QQ) — StatQuest · 22 min
- [StatQuest: PCA main ideas in only 5 minutes](https://www.youtube.com/watch?v=HMOI_lkzW08) — StatQuest · 6 min
- [StatQuest: PCA - Practical Tips](https://www.youtube.com/watch?v=oRvgq966yZg) — StatQuest · 8 min
- [StatQuest: PCA in Python](https://www.youtube.com/watch?v=Lsue2gEM9D0) — StatQuest · 12 min

*2 h 3 min of video this week (≈ 1 h 39 min at 1.25×)*

- **Do:** Compress a photo with a truncated SVD at ranks 5, 20 and 50 and plot the error. Implement PCA from scratch (centre, covariance, eigendecomposition) and compare with sklearn's PCA on the Iris dataset.

<a id="phase-calc"></a>

## Calculus & vector calculus

*Part 1 · Mathematics · §3 · weeks 33–36 (4 weeks)*

**Deliverable:** You can differentiate and integrate, compute gradients, Jacobians and Hessians by hand, and approximate derivatives and integrals numerically.

3Blue1Brown builds the intuition, Khan Academy covers multivariable calculus in short steps, and MIT’s Matrix Calculus for ML connects it to neural networks.

### Calculus: single-variable, multivariable, vector & matrix calculus, numerical methods — weeks 33–36 (§3)

- [Khan Academy Multivariable calculus](https://www.khanacademy.org/math/multivariable-calculus)
- [MIT 18.S096 Matrix Calculus for ML (notes)](https://ocw.mit.edu/courses/18-s096-matrix-calculus-for-machine-learning-and-beyond-january-iap-2023/)

<a id="week-33"></a>

#### Week 33 · part 1 of 4 · §3

- [The essence of calculus](https://www.youtube.com/watch?v=WUvTyaaNkzM) — 3Blue1Brown · 17 min
- [The paradox of the derivative](https://www.youtube.com/watch?v=9vKqVkMQHKk) — 3Blue1Brown · 17 min
- [Derivative formulas through geometry](https://www.youtube.com/watch?v=S0_qX4VJhMQ) — 3Blue1Brown · 18 min
- [Visualizing the chain rule and product rule](https://www.youtube.com/watch?v=YG15m2VwSjA) — 3Blue1Brown · 16 min
- [What's so special about Euler's number e?](https://www.youtube.com/watch?v=m2MIpDrF7Es) — 3Blue1Brown · 14 min
- [Implicit differentiation, what's going on here?](https://www.youtube.com/watch?v=qb40J4N1fa4) — 3Blue1Brown · 16 min
- [Limits, L'Hôpital's rule, and epsilon delta definitions](https://www.youtube.com/watch?v=kfF40MiS7zA) — 3Blue1Brown · 18 min
- [Limits to define continuity](https://www.youtube.com/watch?v=kdEQGfeC0SE) — Khan Academy · 11 min

*2 h 6 min of video this week (≈ 1 h 41 min at 1.25×)*

- **Do:** Khan Academy: limits, continuity and the derivative rules (chain, product, quotient). Differentiate 20 functions by hand and check them with SymPy.

<a id="week-34"></a>

#### Week 34 · part 2 of 4 · §3

- [Integration and the fundamental theorem of calculus](https://www.youtube.com/watch?v=rfG8ce4nNh0) — 3Blue1Brown · 21 min
- [What does area have to do with slope?](https://www.youtube.com/watch?v=FnJqaIESC2s) — 3Blue1Brown · 13 min
- [Higher order derivatives](https://www.youtube.com/watch?v=BLkz5LGWihw) — 3Blue1Brown · 6 min
- [Taylor series](https://www.youtube.com/watch?v=3d6DsjIBzJ4) — 3Blue1Brown · 22 min
- [The other way to visualize derivatives](https://www.youtube.com/watch?v=CfW845LNObM) — 3Blue1Brown · 14 min
- [_-substitution intro](https://www.youtube.com/watch?v=b76wePnIBdU) — Khan Academy · 5 min
- [Multivariable functions](https://www.youtube.com/watch?v=TrcCbdWwCBc) — Khan Academy · 6 min
- [Vector fields, introduction](https://www.youtube.com/watch?v=5FWAVmwMXWg) — Khan Academy · 5 min
- [Partial derivatives, introduction](https://www.youtube.com/watch?v=AXqhWeUEtQU) — Khan Academy · 11 min
- [Partial derivatives and graphs](https://www.youtube.com/watch?v=dfvnCHqzK54) — Khan Academy · 7 min
- [Gradient](https://www.youtube.com/watch?v=tIpKfDc295M) — Khan Academy · 6 min
- [Gradient and graphs](https://www.youtube.com/watch?v=_-02ze7tf08) — Khan Academy · 6 min
- [Directional derivative](https://www.youtube.com/watch?v=N_ZRcLheNv0) — Khan Academy · 7 min
- [Directional derivatives and slope](https://www.youtube.com/watch?v=4tdyIGIEtNU) — Khan Academy · 9 min

*2 h 18 min of video this week (≈ 1 h 50 min at 1.25×)*

- **Do:** Plot the Taylor polynomials of eˣ, sin x and ln(1+x) at increasing order; do 10 integrals by substitution; compute partial derivatives, gradients and directional derivatives of 5 functions.

<a id="week-35"></a>

#### Week 35 · part 3 of 4 · §3

- [Why the gradient is the direction of steepest ascent](https://www.youtube.com/watch?v=TEB2z7ZlRAw) — Khan Academy · 11 min
- [Gradient and contour maps](https://www.youtube.com/watch?v=ZTbTYEMvo10) — Khan Academy · 6 min
- [Multivariable chain rule](https://www.youtube.com/watch?v=NO3AqAaAE6o) — Khan Academy · 10 min
- [Multivariable chain rule intuition](https://www.youtube.com/watch?v=hFvBZf-Jx28) — Khan Academy · 8 min
- [Vector form of the multivariable chain rule](https://www.youtube.com/watch?v=qZlBjnC3iro) — Khan Academy · 5 min
- [Divergence intuition, part 1](https://www.youtube.com/watch?v=c0MR-vWiUPU) — Khan Academy · 6 min
- [Divergence intuition, part 2](https://www.youtube.com/watch?v=Yeie-aJT2eU) — Khan Academy · 5 min
- [2d curl intuition](https://www.youtube.com/watch?v=eEwZeY51mT0) — Khan Academy · 4 min
- [3d curl intuition, part 1](https://www.youtube.com/watch?v=erMopRd-MXg) — Khan Academy · 6 min
- [Jacobian prerequisite knowledge](https://www.youtube.com/watch?v=VmfTXVG9S0U) — Khan Academy · 9 min
- [Local linearity for a multivariable function](https://www.youtube.com/watch?v=Vnga_psnCAo) — Khan Academy · 5 min
- [The Jacobian matrix](https://www.youtube.com/watch?v=bohL918kXQk) — Khan Academy · 6 min
- [The Jacobian Determinant](https://www.youtube.com/watch?v=p46QWyHQE6M) — Khan Academy · 9 min
- [Local linearization](https://www.youtube.com/watch?v=o7_zS7Bx2VA) — Khan Academy · 9 min
- [What do quadratic approximations look like](https://www.youtube.com/watch?v=80bJA_tSbo4) — Khan Academy · 5 min
- [The Hessian matrix](https://www.youtube.com/watch?v=LbBcuZukCAw) — Khan Academy · 6 min
- [Expressing a quadratic form with a matrix](https://www.youtube.com/watch?v=0yEiCV-xEWQ) — Khan Academy · 8 min
- [Multivariable maxima and minima](https://www.youtube.com/watch?v=ux7EQ3ip2DU) — Khan Academy · 8 min
- [Saddle points](https://www.youtube.com/watch?v=8aAU4r_pUUU) — Khan Academy · 6 min

*2 h 13 min of video this week (≈ 1 h 47 min at 1.25×)*

- **Do:** Plot contour maps with gradient arrows (matplotlib quiver); apply the multivariable chain rule; compute the Jacobian and Hessian of 3 functions and classify their critical points.

<a id="week-36"></a>

#### Week 36 · part 4 of 4 · §3

- [Divergence and curl: The language of Maxwell's equations, fluid flow, and more](https://www.youtube.com/watch?v=rB83DpBJQsE) — 3Blue1Brown · 16 min
- [Lecture 1 Part 1: Introduction and Motivation](https://www.youtube.com/watch?v=0YqjeqLhDDE) — MIT OpenCourseWare · 58 min
- [Numerical Differentiation with Finite Difference Derivatives](https://www.youtube.com/watch?v=9fGaTU1-f-0) — Steve Brunton · 37 min
- [Numerical Integration: Discrete Riemann Integrals and Trapezoid Rule](https://www.youtube.com/watch?v=Xw6W3Ph3Wzc) — Steve Brunton · 30 min

*2 h 20 min of video this week (≈ 1 h 52 min at 1.25×)*

- **Do:** Derive the gradient of ‖Ax − b‖² and of softmax + cross-entropy; check both with finite differences. Implement the trapezoid rule and Simpson's rule and compare their errors.

<a id="phase-prob"></a>

## Probability, statistics & information theory

*Part 1 · Mathematics · §4 · weeks 37–44 (8 weeks)*

**Deliverable:** You can model uncertainty with distributions, compute expectations, test hypotheses, estimate parameters by maximum likelihood, and reason with entropy and KL divergence.

Harvard Stat 110 (Joe Blitzstein) is the gold standard for probability; StatQuest makes the statistics painless. Do the Stat 110 strategic-practice problems (free on stat110.net).

### Probability with Harvard Stat 110 — weeks 37–41 (§4)

- [Stat 110 strategic practice, homework & free book](http://stat110.net)

<a id="week-37"></a>

#### Week 37 · part 1 of 5 · §4

- [Lecture 1: Probability and Counting](https://www.youtube.com/watch?v=KbB0FjPg0mw) — Harvard Stat 110 · Joe Blitzstein · 46 min
- [Lecture 2: Story Proofs, Axioms of Probability](https://www.youtube.com/watch?v=FJd_1H3rZGg) — Harvard Stat 110 · Joe Blitzstein · 46 min
- [Lecture 3: Birthday Problem, Properties of Probability](https://www.youtube.com/watch?v=LZ5Wergp_PA) — Harvard Stat 110 · Joe Blitzstein · 49 min
- [Lecture 4: Conditional Probability](https://www.youtube.com/watch?v=P7NE4WF8j-Q) — Harvard Stat 110 · Joe Blitzstein · 25 min · watch 0:00 → 25:00

*2 h 46 min of video this week (≈ 2 h 13 min at 1.25×)*

- **Do:** Stat 110 strategic practice and homework 1. Simulate the birthday problem in Python and compare with the exact answer.

<a id="week-38"></a>

#### Week 38 · part 2 of 5 · §4

- [Lecture 4: Conditional Probability](https://www.youtube.com/watch?v=P7NE4WF8j-Q&t=1500s) — Harvard Stat 110 · Joe Blitzstein · 25 min · watch 25:00 → 49:45
- [Lecture 5: Conditioning Continued, Law of Total Probability](https://www.youtube.com/watch?v=JzDvVgNDxo8) — Harvard Stat 110 · Joe Blitzstein · 50 min
- [Lecture 6: Monty Hall, Simpson's Paradox](https://www.youtube.com/watch?v=fDcjhAKuhqQ) — Harvard Stat 110 · Joe Blitzstein · 49 min
- [Lecture 7: Gambler's Ruin and Random Variables](https://www.youtube.com/watch?v=PNrqCdslGi4) — Harvard Stat 110 · Joe Blitzstein · 52 min

*2 h 56 min of video this week (≈ 2 h 20 min at 1.25×)*

- **Do:** Strategic practice on conditioning. Simulate Monty Hall 100,000 times; build a small table that shows Simpson's paradox.

<a id="week-39"></a>

#### Week 39 · part 3 of 5 · §4

- [Lecture 8: Random Variables and Their Distributions](https://www.youtube.com/watch?v=k2BB0p8byGA) — Harvard Stat 110 · Joe Blitzstein · 50 min
- [Lecture 9: Expectation, Indicator Random Variables, Linearity](https://www.youtube.com/watch?v=LX2q356N2rU) — Harvard Stat 110 · Joe Blitzstein · 50 min
- [Lecture 10: Expectation Continued](https://www.youtube.com/watch?v=P1fSFvhPf7Q) — Harvard Stat 110 · Joe Blitzstein · 50 min

*2 h 31 min of video this week (≈ 2 h 1 min at 1.25×)*

- **Do:** Strategic practice on random variables and expectation. Use indicator variables to find the expected number of people who get their own hat back.

<a id="week-40"></a>

#### Week 40 · part 4 of 5 · §4

- [Lecture 11: The Poisson distribution](https://www.youtube.com/watch?v=TD1N4hxqMzY) — Harvard Stat 110 · Joe Blitzstein · 43 min
- [Lecture 12: Discrete vs. Continuous, the Uniform](https://www.youtube.com/watch?v=Tci---bVs60) — Harvard Stat 110 · Joe Blitzstein · 50 min
- [Lecture 13: Normal distribution](https://www.youtube.com/watch?v=72QjzHnYvL0) — Harvard Stat 110 · Joe Blitzstein · 51 min

*2 h 24 min of video this week (≈ 1 h 55 min at 1.25×)*

- **Do:** Plot the PMFs and PDFs of the Bernoulli, Binomial, Poisson, Uniform and Normal distributions with scipy.stats; show that Binomial(n, λ/n) approaches Poisson(λ).

<a id="week-41"></a>

#### Week 41 · part 5 of 5 · §4

- [Lecture 14: Location, Scale, and LOTUS](https://www.youtube.com/watch?v=9vp1Ll2NpRw) — Harvard Stat 110 · Joe Blitzstein · 49 min
- [Lecture 19: Joint, Conditional, and Marginal Distributions](https://www.youtube.com/watch?v=J70dP_AECzQ) — Harvard Stat 110 · Joe Blitzstein · 50 min
- [Lecture 29: Law of Large Numbers and Central Limit Theorem](https://www.youtube.com/watch?v=OprNqnHsVIA) — Harvard Stat 110 · Joe Blitzstein · 50 min
- [Bayes theorem, the geometry of changing beliefs](https://www.youtube.com/watch?v=HZGCoVF3YvM) — 3Blue1Brown · 15 min

*2 h 44 min of video this week (≈ 2 h 11 min at 1.25×)*

- **Do:** Strategic practice on joint distributions. Simulate the central limit theorem: average n uniform samples for n = 1, 2, 5, 30 and plot the histograms.

### Statistics & information theory: sampling, testing, intervals, likelihood, Bayes, entropy, KL — weeks 42–44 (§4)

- [An Introduction to Statistical Learning (free book)](https://www.statlearning.com/)

<a id="week-42"></a>

#### Week 42 · part 1 of 3 · §4

- [The Normal Distribution](https://www.youtube.com/watch?v=rzFX5NWojp0) — StatQuest · 5 min
- [Population and Estimated Parameters](https://www.youtube.com/watch?v=vikkiwjQqfU) — StatQuest · 15 min
- [Calculating the Mean, Variance and Standard Deviation](https://www.youtube.com/watch?v=SzZ6GpcfoQY) — StatQuest · 14 min
- [Covariance](https://www.youtube.com/watch?v=qtaqvPAeEJY) — StatQuest · 22 min
- [Pearson's Correlation](https://www.youtube.com/watch?v=xZ_z8KWkhXE) — StatQuest · 19 min
- [The Central Limit Theorem](https://www.youtube.com/watch?v=YAlJCEDH2uY) — StatQuest · 8 min
- [Standard Deviation vs Standard Error](https://www.youtube.com/watch?v=A82brFpdr9g) — StatQuest · 3 min
- [The standard error](https://www.youtube.com/watch?v=XNgt7F6FqDU) — StatQuest · 12 min
- [Sampling from a Distribution](https://www.youtube.com/watch?v=XLCWeSVzHUU) — StatQuest · 4 min
- [Bootstrapping Main Ideas](https://www.youtube.com/watch?v=Xz0x-8-cgaQ) — StatQuest · 9 min
- [Hypothesis Testing and The Null Hypothesis](https://www.youtube.com/watch?v=0oc49DyA3hU) — StatQuest · 15 min
- [Alternative Hypotheses: Main Ideas](https://www.youtube.com/watch?v=5koKb5B_YWo) — StatQuest · 10 min

*2 h 16 min of video this week (≈ 1 h 49 min at 1.25×)*

- **Do:** Compute mean, variance, standard deviation, covariance and correlation by hand and with NumPy; bootstrap a 95% confidence interval for a median.

<a id="week-43"></a>

#### Week 43 · part 2 of 3 · §4

- [p-values: What they are and how to interpret them](https://www.youtube.com/watch?v=vemZtEM63GY) — StatQuest · 11 min
- [How to calculate p-values](https://www.youtube.com/watch?v=JQc3yx0-Q9E) — StatQuest · 25 min
- [p-hacking: What it is and how to avoid it!](https://www.youtube.com/watch?v=HDCOUXE3HMM) — StatQuest · 14 min
- [Statistical Power](https://www.youtube.com/watch?v=Rsc5znwR5FA) — StatQuest · 8 min
- [Confidence Intervals](https://www.youtube.com/watch?v=TqOeMYtOc1w) — StatQuest · 7 min
- [In Statistics, Probability is not Likelihood.](https://www.youtube.com/watch?v=pYxNSUDSFH4) — StatQuest · 5 min
- [Maximum Likelihood, clearly explained](https://www.youtube.com/watch?v=XepXtl9YKwc) — StatQuest · 6 min
- [Maximum Likelihood For the Normal Distribution, step-by-step](https://www.youtube.com/watch?v=Dn6b9fCIUpM) — StatQuest · 20 min
- [17. Bayesian Statistics](https://www.youtube.com/watch?v=bFZ-0FH5hfs) — MIT OpenCourseWare · 39 min · watch 0:00 → 39:00

*2 h 15 min of video this week (≈ 1 h 48 min at 1.25×)*

- **Do:** Run a t-test and a chi-square test with scipy.stats on a real dataset; derive the maximum-likelihood estimates for a Bernoulli and a Normal by hand.

<a id="week-44"></a>

#### Week 44 · part 3 of 3 · §4

- [17. Bayesian Statistics](https://www.youtube.com/watch?v=bFZ-0FH5hfs&t=2340s) — MIT OpenCourseWare · 39 min · watch 39:00 → 1:18:05
- [Entropy (for data science)](https://www.youtube.com/watch?v=YtebGVx-Fxw) — StatQuest · 17 min
- [Mutual Information](https://www.youtube.com/watch?v=eJIp_mgVLwE) — StatQuest · 16 min
- [A Short Introduction to Entropy, Cross-Entropy and KL-Divergence](https://www.youtube.com/watch?v=ErfnhcEV1O8) — Aurélien Géron · 11 min
- [Cross-entropy: Compression ratios as loss functions \| Compression is Intelligence, part 2](https://www.youtube.com/watch?v=GlYgs6v2YfU) — 3Blue1Brown · 34 min

*1 h 56 min of video this week (≈ 1 h 33 min at 1.25×)*

- **Do:** Do a Beta–Binomial Bayesian update by hand; compute the entropy of a fair coin and a loaded die; compute KL(p‖q) and KL(q‖p) for two distributions to see that KL is not symmetric.

<a id="phase-opt"></a>

## Optimisation & numerical mathematics

*Part 1 · Mathematics · §5 · weeks 45–47 (3 weeks)*

**Deliverable:** You can implement gradient descent, SGD, momentum and Adam(W) from scratch, recognise convex problems, solve constrained ones with Lagrange/KKT, and avoid numerical blow-ups.

Short, focused videos on the optimisers every network uses, then Stephen Boyd’s first convex-optimisation lecture and the numerics of floating point. Quantisation maths comes later, in the LLM-inference block, where it is used.

### Gradient descent and the optimisers deep learning uses — weeks 45–45 (§5)

<a id="week-45"></a>

#### Week 45 · part 1 of 1 · §5

- [Gradient Descent, Step-by-Step](https://www.youtube.com/watch?v=sDv4f4s2SB8) — StatQuest · 24 min
- [Stochastic Gradient Descent](https://www.youtube.com/watch?v=vMh0zPT0tLI) — StatQuest · 11 min
- [Mini Batch Gradient Descent](https://www.youtube.com/watch?v=4qJaSmvhxi8) — DeepLearning.AI · Andrew Ng · 11 min
- [Understanding Mini-Batch Gradient Dexcent](https://www.youtube.com/watch?v=-_4Zi8fCZO4) — DeepLearning.AI · Andrew Ng · 11 min
- [Exponentially Weighted Averages](https://www.youtube.com/watch?v=lAq96T8FkTw) — DeepLearning.AI · Andrew Ng · 6 min
- [Understanding Exponentially Weighted Averages](https://www.youtube.com/watch?v=NxTFlzBjS-4) — DeepLearning.AI · Andrew Ng · 10 min
- [Bias Correction of Exponentially Weighted Averages](https://www.youtube.com/watch?v=lWzo8CajF5s) — DeepLearning.AI · Andrew Ng · 4 min
- [Gradient Descent With Momentum](https://www.youtube.com/watch?v=k8fTYJPd3_I) — DeepLearning.AI · Andrew Ng · 9 min
- [RMSProp](https://www.youtube.com/watch?v=_e-LFe_igno) — DeepLearning.AI · Andrew Ng · 8 min
- [Adam Optimization Algorithm](https://www.youtube.com/watch?v=JXQT_vxqwIs) — DeepLearning.AI · Andrew Ng · 7 min
- [Learning Rate Decay](https://www.youtube.com/watch?v=QzulmoOg2JE) — DeepLearning.AI · Andrew Ng · 7 min
- [The Algorithm that Helps Machines Learn \| AdamW](https://www.youtube.com/watch?v=1_nujVNUsto) — Jia-Bin Huang · 7 min

*1 h 56 min of video this week (≈ 1 h 33 min at 1.25×)*

- **Do:** Implement batch gradient descent, SGD, mini-batch SGD, momentum, RMSProp, Adam and AdamW from scratch in NumPy; run them on the Rosenbrock function and plot their paths.

### Convex & constrained optimisation — weeks 46–46 (§5)

- [Boyd & Vandenberghe, Convex Optimization (free book)](https://web.stanford.edu/~boyd/cvxbook/)
- [CVXPY](https://www.cvxpy.org/)

<a id="week-46"></a>

#### Week 46 · part 1 of 1 · §5

- [What Is Mathematical Optimization?](https://www.youtube.com/watch?v=AM6BY4btj-M) — Visually Explained · 12 min
- [Convexity and The Principle of Duality](https://www.youtube.com/watch?v=d0CF3d5aEGc) — Visually Explained · 10 min
- [Constrained optimization introduction](https://www.youtube.com/watch?v=vwUV2IDLP8Q) — Khan Academy · 6 min
- [Lagrange multipliers, using tangency to solve constrained optimization](https://www.youtube.com/watch?v=yuqB-d5MjZA) — Khan Academy · 9 min
- [The Lagrangian](https://www.youtube.com/watch?v=hQ4UNu1P2kw) — Khan Academy · 12 min
- [Meaning of Lagrange multiplier](https://www.youtube.com/watch?v=m-G3K2GPmEQ) — Khan Academy · 10 min
- [The Karush–Kuhn–Tucker (KKT) Conditions and the Interior Point Method for Convex Optimization](https://www.youtube.com/watch?v=uh1Dk68cfWs) — Visually Explained · 22 min
- [Convex Optimization, lecture 1 — Stephen Boyd (Stanford EE364A)](https://www.youtube.com/watch?v=kV1ru-Inzl4) — Stanford EE364A · Stephen Boyd · 1 h 18 min

*2 h 40 min of video this week (≈ 2 h 8 min at 1.25×)*

- **Do:** Solve 3 constrained problems with Lagrange multipliers by hand and check them with scipy.optimize.minimize (SLSQP). Solve a least-squares problem and a linear programme with CVXPY.

### Numerical stability, floating point & numerical linear algebra — weeks 47–47 (§5)

<a id="week-47"></a>

#### Week 47 · part 1 of 1 · §5

- [Floating Point Numbers - Computerphile](https://www.youtube.com/watch?v=PZRI1IfStY0) — Computerphile · 9 min
- [how floating point works](https://www.youtube.com/watch?v=dQhj5RGtag0) — jan Misali · 18 min
- [The log-sum-exp trick (NLP817 5.12)](https://www.youtube.com/watch?v=MZ2VM32h37g) — Herman Kamper · 9 min
- [Linear Systems of Equations, Ax=b](https://www.youtube.com/watch?v=N9uf0YGDaWk) — Steve Brunton · 10 min
- [Linear Systems of Equations, Least Squares Regression, Pseudoinverse](https://www.youtube.com/watch?v=PjeOmOz9jSY) — Steve Brunton · 12 min
- [Least Squares Regression and the SVD](https://www.youtube.com/watch?v=02QCtHM1qb4) — Steve Brunton · 6 min
- [Randomized Singular Value Decomposition (SVD)](https://www.youtube.com/watch?v=fJ2EyvR85ro) — Steve Brunton · 13 min

*1 h 16 min of video this week (≈ 1 h 1 min at 1.25×)*

- **Do:** Show why 0.1 + 0.2 ≠ 0.3 in Python; compute softmax naively and with the log-sum-exp trick on [1000, 1001, 1002]; solve an ill-conditioned least-squares problem (check np.linalg.cond) with the normal equations, QR and SVD and compare the errors. A lighter week: use the spare time to finish earlier exercises.

<a id="phase-cpp"></a>

## C & C++ for performance

*Part 2 · Programming · §7 · weeks 48–55 (8 weeks)*

**Deliverable:** You can manage memory by hand, write modern C++ (classes, templates, smart pointers, move semantics), use threads, and make code fast with caches and SIMD.

CS50x teaches C and memory; The Cherno teaches modern C++; MIT 6.172 and CppCon talks teach performance. If you did the chip-design plan, CS61C already covered C, caches and SIMD: skim those weeks.

### C and memory (Harvard CS50x) — weeks 48–51 (§7)

- [CS50x problem sets](https://cs50.harvard.edu/x/)

<a id="week-48"></a>

#### Week 48 · part 1 of 4 · §7

- [Lecture 1 - C](https://www.youtube.com/watch?v=cwtpLIWylAw) — Harvard CS50x · 2 h 28 min

*2 h 28 min of video this week (≈ 1 h 58 min at 1.25×)*

- **Do:** CS50x Problem Set 1 in C (Mario and Cash or Credit).

<a id="week-49"></a>

#### Week 49 · part 2 of 4 · §7

- [Lecture 2 - Arrays](https://www.youtube.com/watch?v=4vU4aEFmTSo) — Harvard CS50x · 2 h 12 min

*2 h 12 min of video this week (≈ 1 h 46 min at 1.25×)*

- **Do:** CS50x Problem Set 2 (Readability and Caesar or Substitution).

<a id="week-50"></a>

#### Week 50 · part 3 of 4 · §7

- [Lecture 4 - Memory](https://www.youtube.com/watch?v=F9-yqoS7b8w) — Harvard CS50x · 2 h 17 min

*2 h 17 min of video this week (≈ 1 h 50 min at 1.25×)*

- **Do:** CS50x Problem Set 4 (Volume, Filter, Recover); run valgrind until it reports no leaks.

<a id="week-51"></a>

#### Week 51 · part 4 of 4 · §7

- [Lecture 5 - Data Structures](https://www.youtube.com/watch?v=0euvEdPwQnQ) — Harvard CS50x · 2 h 3 min

*2 h 3 min of video this week (≈ 1 h 38 min at 1.25×)*

- **Do:** CS50x Problem Set 5 (Speller): build a hash table with structs and pointers.

### Modern C++ (The Cherno) — weeks 52–53 (§7)

- [learncpp.com (free C++ tutorial)](https://www.learncpp.com/)

<a id="week-52"></a>

#### Week 52 · part 1 of 2 · §7

- [How C++ Works](https://www.youtube.com/watch?v=SfGuIVzE_Os) — The Cherno · 20 min
- [POINTERS in C++](https://www.youtube.com/watch?v=DTxHyVn0ODg) — The Cherno · 17 min
- [REFERENCES in C++](https://www.youtube.com/watch?v=IzoFn3dfsPA) — The Cherno · 10 min
- [CLASSES in C++](https://www.youtube.com/watch?v=2BP8NhxjrO0) — The Cherno · 9 min
- [How to Write a C++ Class](https://www.youtube.com/watch?v=3dHBFBw13E0) — The Cherno · 12 min
- [Constructors in C++](https://www.youtube.com/watch?v=FXhALMsHwEY) — The Cherno · 7 min
- [Inheritance in C++](https://www.youtube.com/watch?v=X8nYM8wdNRE) — The Cherno · 8 min
- [Virtual Functions in C++](https://www.youtube.com/watch?v=oIV2KchSyGQ) — The Cherno · 7 min
- [CONST in C++](https://www.youtube.com/watch?v=4fJBrditnJU) — The Cherno · 13 min
- [The NEW Keyword in C++](https://www.youtube.com/watch?v=NUZdUSqsCs4) — The Cherno · 11 min
- [Object Lifetime in C++ (Stack/Scope Lifetimes)](https://www.youtube.com/watch?v=iNuTwvD6ciI) — The Cherno · 11 min
- [SMART POINTERS in C++ (std::unique_ptr, std::shared_ptr, std::weak_ptr)](https://www.youtube.com/watch?v=UOB7-B2MfwA) — The Cherno · 12 min
- [Copying and Copy Constructors in C++](https://www.youtube.com/watch?v=BvR1Pgzzr38) — The Cherno · 21 min

*2 h 37 min of video this week (≈ 2 h 5 min at 1.25×)*

- **Do:** Write a C++ Vector2 and Matrix class with constructors, operator overloads, inheritance and const-correctness; replace raw new/delete with std::unique_ptr.

<a id="week-53"></a>

#### Week 53 · part 2 of 2 · §7

- [Dynamic Arrays in C++ (std::vector)](https://www.youtube.com/watch?v=PocJ5jXv8No) — The Cherno · 14 min
- [Templates in C++](https://www.youtube.com/watch?v=I-hZkUa9mIs) — The Cherno · 18 min
- [Stack vs Heap Memory in C++](https://www.youtube.com/watch?v=wJ1L2nSIV1s) — The Cherno · 20 min
- [Lambdas in C++](https://www.youtube.com/watch?v=mWgmBBz0y8c) — The Cherno · 12 min
- [Threads in C++](https://www.youtube.com/watch?v=wXBcwHwIt_I) — The Cherno · 12 min
- [BENCHMARKING in C++ (how to measure performance)](https://www.youtube.com/watch?v=YG4jexlSAjc) — The Cherno · 15 min
- [Track MEMORY ALLOCATIONS the Easy Way in C++](https://www.youtube.com/watch?v=sLlGEUO_EGE) — The Cherno · 13 min
- [lvalues and rvalues in C++](https://www.youtube.com/watch?v=fbYknr-HPYE) — The Cherno · 14 min
- [Move Semantics in C++](https://www.youtube.com/watch?v=ehMg6zvXuMY) — The Cherno · 13 min
- [std::move and the Move Assignment Operator in C++](https://www.youtube.com/watch?v=OWNeCTd7yQE) — The Cherno · 16 min

*2 h 27 min of video this week (≈ 1 h 58 min at 1.25×)*

- **Do:** Write a templated dynamic array with move semantics; sum a large vector with several std::threads; benchmark with std::chrono.

### Performance: profiling, caches, SIMD, concurrency — weeks 54–55 (§7)

- [MIT 6.172 on OpenCourseWare](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/)

<a id="week-54"></a>

#### Week 54 · part 1 of 2 · §7

- [1. Introduction and Matrix Multiplication](https://www.youtube.com/watch?v=o7h_sYMk_oc) — MIT 6.172 Performance Engineering · 1 h
- [code::dive conference 2014 - Scott Meyers: Cpu Caches and Why You Care](https://www.youtube.com/watch?v=WDIkqP4JbkE) — NOKIA Technology Center Wrocław · 1 h 17 min
- [10. Measurement and Timing](https://www.youtube.com/watch?v=LvX3g45ynu8) — MIT 6.172 Performance Engineering · 41 min · watch 0:00 → 41:00

*2 h 58 min of video this week (≈ 2 h 23 min at 1.25×)*

- **Do:** Reproduce the lecture-1 matrix-multiply speed-ups in C: loop order, -O3, tiling. Profile with perf and measure each version.

<a id="week-55"></a>

#### Week 55 · part 2 of 2 · §7

- [10. Measurement and Timing](https://www.youtube.com/watch?v=LvX3g45ynu8&t=2460s) — MIT 6.172 Performance Engineering · 40 min · watch 41:00 → 1:21:28
- [The Art of SIMD Programming by Sergey Slotin](https://www.youtube.com/watch?v=vIRjSdTCIEU) — Performance Summit · 52 min
- [Back to Basics: Concurrency - Arthur O'Dwyer - CppCon 2020](https://www.youtube.com/watch?v=F6Ipn7gCOsY) — CppCon · 1 h 4 min

*2 h 37 min of video this week (≈ 2 h 6 min at 1.25×)*

- **Do:** Vectorise a dot product with AVX2 intrinsics (or check auto-vectorisation with -fopt-info-vec); parallelise it with std::thread and OpenMP and plot the speed-up against the thread count.

<a id="phase-cs"></a>

## Computer science fundamentals

*Part 2 · Programming · §8 · weeks 56–73 (18 weeks)*

**Deliverable:** You can pick and analyse the right data structure and algorithm, and explain how compilers, languages, networks, operating systems, databases and distributed systems work.

MIT 6.006 is the algorithms core; each systems topic uses its best-known free course. Solve problems on LeetCode or NeetCode alongside 6.006.

### Algorithms & data structures (MIT 6.006) — weeks 56–62 (§8)

- [MIT 6.006 on OpenCourseWare (problem sets)](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)
- [NeetCode roadmap](https://neetcode.io/roadmap)

<a id="week-56"></a>

#### Week 56 · part 1 of 7 · §8

- [1. Algorithms and Computation](https://www.youtube.com/watch?v=ZA-tUyM_y7s) — MIT 6.006 Algorithms · 46 min
- [2. Data Structures and Dynamic Arrays](https://www.youtube.com/watch?v=CHhwJjR0mZA) — MIT 6.006 Algorithms · 50 min
- [Big O Notation](https://www.youtube.com/watch?v=v4cd1O4zkGw) — HackerRank · 9 min
- [Data Structures: Linked Lists](https://www.youtube.com/watch?v=njTh_OwMljA) — HackerRank · 8 min
- [Data Structures: Stacks and Queues](https://www.youtube.com/watch?v=wjI1WNcIntg) — HackerRank · 6 min
- [3. Sets and Sorting](https://www.youtube.com/watch?v=oS9aPzUNG-s) — MIT 6.006 Algorithms · 26 min · watch 0:00 → 26:00

*2 h 24 min of video this week (≈ 1 h 55 min at 1.25×)*

- **Do:** Implement a dynamic array, linked list, stack and queue in Python. NeetCode 150: the first 5 ‘Arrays & Hashing’ problems.

<a id="week-57"></a>

#### Week 57 · part 2 of 7 · §8

- [3. Sets and Sorting](https://www.youtube.com/watch?v=oS9aPzUNG-s&t=1560s) — MIT 6.006 Algorithms · 27 min · watch 26:00 → 52:56
- [4. Hashing](https://www.youtube.com/watch?v=Nu8YGneFCWE) — MIT 6.006 Algorithms · 53 min
- [5. Linear Sorting](https://www.youtube.com/watch?v=yndgIDO0zQQ) — MIT 6.006 Algorithms · 52 min

*2 h 12 min of video this week (≈ 1 h 45 min at 1.25×)*

- **Do:** Implement merge sort, quicksort, binary search and counting sort; time them on 10⁶ integers. NeetCode: 5 hashing problems.

<a id="week-58"></a>

#### Week 58 · part 3 of 7 · §8

- [6. Binary Trees, Part 1](https://www.youtube.com/watch?v=76dhtgZt38A) — MIT 6.006 Algorithms · 51 min
- [7. Binary Trees, Part 2: AVL](https://www.youtube.com/watch?v=U1JYwHcFfso) — MIT 6.006 Algorithms · 54 min
- [8. Binary Heaps](https://www.youtube.com/watch?v=Xnpo1atN-Iw) — MIT 6.006 Algorithms · 51 min

*2 h 36 min of video this week (≈ 2 h 5 min at 1.25×)*

- **Do:** Implement a binary search tree (insert, delete, traversals) and a binary heap. NeetCode: 5 tree problems.

<a id="week-59"></a>

#### Week 59 · part 4 of 7 · §8

- [Data Structures: Heaps](https://www.youtube.com/watch?v=t0Cq6tVNRBA) — HackerRank · 11 min
- [Data Structures: Tries](https://www.youtube.com/watch?v=zIjfhVPRZCg) — HackerRank · 5 min
- [9. Breadth-First Search](https://www.youtube.com/watch?v=oFVYVzlvk9c) — MIT 6.006 Algorithms · 53 min
- [10. Depth-First Search](https://www.youtube.com/watch?v=IBfWDYSffUU) — MIT 6.006 Algorithms · 52 min
- [11. Weighted Shortest Paths](https://www.youtube.com/watch?v=5cF5Bgv59Sc) — MIT 6.006 Algorithms · 29 min · watch 0:00 → 29:00

*2 h 30 min of video this week (≈ 2 h at 1.25×)*

- **Do:** Implement a trie, and BFS and DFS on a grid. NeetCode: 5 graph problems.

<a id="week-60"></a>

#### Week 60 · part 5 of 7 · §8

- [11. Weighted Shortest Paths](https://www.youtube.com/watch?v=5cF5Bgv59Sc&t=1740s) — MIT 6.006 Algorithms · 29 min · watch 29:00 → 57:33
- [12. Bellman-Ford](https://www.youtube.com/watch?v=f9cVS_URPc0) — MIT 6.006 Algorithms · 58 min
- [13. Dijkstra](https://www.youtube.com/watch?v=NSHizBK9JD8) — MIT 6.006 Algorithms · 57 min

*2 h 24 min of video this week (≈ 1 h 55 min at 1.25×)*

- **Do:** Implement Dijkstra with heapq and Bellman–Ford; test them on random graphs against networkx.

<a id="week-61"></a>

#### Week 61 · part 6 of 7 · §8

- [15. Dynamic Programming, Part 1: SRTBOT, Fib, DAGs, Bowling](https://www.youtube.com/watch?v=r4-cftqTcdI) — MIT 6.006 Algorithms · 57 min
- [16. Dynamic Programming, Part 2: LCS, LIS, Coins](https://www.youtube.com/watch?v=KLBCUx1is2c) — MIT 6.006 Algorithms · 59 min
- [17. Dynamic Programming, Part 3: APSP, Parens, Piano](https://www.youtube.com/watch?v=TDo3r5M1LNo) — MIT 6.006 Algorithms · 32 min · watch 0:00 → 32:00

*2 h 28 min of video this week (≈ 1 h 58 min at 1.25×)*

- **Do:** Solve 6 dynamic-programming problems: climbing stairs, coin change, longest common subsequence, edit distance, 0/1 knapsack, longest increasing subsequence.

<a id="week-62"></a>

#### Week 62 · part 7 of 7 · §8

- [17. Dynamic Programming, Part 3: APSP, Parens, Piano](https://www.youtube.com/watch?v=TDo3r5M1LNo&t=1920s) — MIT 6.006 Algorithms · 32 min · watch 32:00 → 1:03:45
- [18. Dynamic Programming, Part 4: Rods, Subset Sum, Pseudopolynomial](https://www.youtube.com/watch?v=i9OAOk0CUQE) — MIT 6.006 Algorithms · 1 h 4 min
- [19. Complexity](https://www.youtube.com/watch?v=JbafQJx1CIA) — MIT 6.006 Algorithms · 59 min

*2 h 35 min of video this week (≈ 2 h 4 min at 1.25×)*

- **Do:** NeetCode: 5 more DP problems. Write one page on P, NP and NP-complete with an example of each.

### Compilers & programming-language theory — weeks 63–64 (§8)

_The Alex Aiken compiler lectures are a fan upload of Stanford’s free compilers course; Cornell CS 3110 covers functional programming and interpreters._

- [Crafting Interpreters (free book)](https://craftinginterpreters.com/)

<a id="week-63"></a>

#### Week 63 · part 1 of 2 · §8

- [01-01: Introduction](https://www.youtube.com/watch?v=lOA-XyHRHAE) — Stanford Compilers · Alex Aiken (mirror) · 8 min
- [01-02: Structure of a Compiler](https://www.youtube.com/watch?v=bt26YlTG7gY) — Stanford Compilers · Alex Aiken (mirror) · 14 min
- [01-03: The Economy of Programming Languages](https://www.youtube.com/watch?v=zIhEzzmtgjw) — Stanford Compilers · Alex Aiken (mirror) · 20 min
- [03-01: Lexical Analysis Part 1](https://www.youtube.com/watch?v=n9LJAKJ8bTc) — Stanford Compilers · Alex Aiken (mirror) · 11 min
- [05-01: Introduction to Parsing](https://www.youtube.com/watch?v=-8CDq8KwQfo) — Stanford Compilers · Alex Aiken (mirror) · 6 min
- [05-02: Context Free Grammars Part 1](https://www.youtube.com/watch?v=eUVrastBd-8) — Stanford Compilers · Alex Aiken (mirror) · 13 min
- [06-03: Recursive Descent Parsing](https://www.youtube.com/watch?v=wMMWK4Ycnsg) — Stanford Compilers · Alex Aiken (mirror) · 7 min
- [09 01 Introduction to Semantic Analysis](https://www.youtube.com/watch?v=jHOnnhT7vpM) — Stanford Compilers · Alex Aiken (mirror) · 4 min
- [09 02 Scope](https://www.youtube.com/watch?v=mMb9JZ-JBPU) — Stanford Compilers · Alex Aiken (mirror) · 8 min
- [09 03 Symbol Tables](https://www.youtube.com/watch?v=PxZspQes-gE) — Stanford Compilers · Alex Aiken (mirror) · 11 min
- [09 04 Types](https://www.youtube.com/watch?v=dpo6CCkSu6U) — Stanford Compilers · Alex Aiken (mirror) · 11 min
- [11-01: Runtime Organization](https://www.youtube.com/watch?v=S-A89dap8tE) — Stanford Compilers · Alex Aiken (mirror) · 7 min
- [12-01: Introduction to Code Generation](https://www.youtube.com/watch?v=G4SCwuhKjs4) — Stanford Compilers · Alex Aiken (mirror) · 8 min
- [14-01: Intermediate Code](https://www.youtube.com/watch?v=mnDQIbKzVcs) — Stanford Compilers · Alex Aiken (mirror) · 9 min
- [14-02: Optimization Overview](https://www.youtube.com/watch?v=iUxQNg0lHaw) — Stanford Compilers · Alex Aiken (mirror) · 14 min

*2 h 30 min of video this week (≈ 2 h at 1.25×)*

- **Do:** Write a tokenizer and a recursive-descent parser for arithmetic expressions in Python that builds an AST.

<a id="week-64"></a>

#### Week 64 · part 2 of 2 · §8

- [14-03: Local Optimization](https://www.youtube.com/watch?v=A515E6DX7eA) — Stanford Compilers · Alex Aiken (mirror) · 26 min
- [16-01: Register Allocation](https://www.youtube.com/watch?v=ijSoQrNnQ8g) — Stanford Compilers · Alex Aiken (mirror) · 10 min
- [Functional Programming - What](https://www.youtube.com/watch?v=JTEwC3HihFc) — Cornell CS 3110 · Michael Clarkson · 7 min
- [Functional Programming - Why Part 1](https://www.youtube.com/watch?v=SKr3ItChPSI) — Cornell CS 3110 · Michael Clarkson · 8 min
- [Higher-Order Functions](https://www.youtube.com/watch?v=rTbinjZ9-oc) — Cornell CS 3110 · Michael Clarkson · 7 min
- [Fold](https://www.youtube.com/watch?v=WKKkIGncRn8) — Cornell CS 3110 · Michael Clarkson · 8 min
- [Compilers and Interpreters](https://www.youtube.com/watch?v=OKcCiMV2dQA) — Cornell CS 3110 · Michael Clarkson · 3 min
- [Compiler Architecture](https://www.youtube.com/watch?v=ei5hwusIV-8) — Cornell CS 3110 · Michael Clarkson · 7 min
- [Tokens and AST](https://www.youtube.com/watch?v=duTIBuK_fdw) — Cornell CS 3110 · Michael Clarkson · 2 min
- [Grammars and BNF](https://www.youtube.com/watch?v=NQacOvZbbX4) — Cornell CS 3110 · Michael Clarkson · 7 min
- [Evaluation Relations](https://www.youtube.com/watch?v=P456qGgeoYs) — Cornell CS 3110 · Michael Clarkson · 6 min
- [SimPL Small Step](https://www.youtube.com/watch?v=348PIgywcss) — Cornell CS 3110 · Michael Clarkson · 7 min
- [SimPL Big Step](https://www.youtube.com/watch?v=Y2hiUqlfW8U) — Cornell CS 3110 · Michael Clarkson · 6 min
- [Environment Model of SimPL](https://www.youtube.com/watch?v=cYnSVZIczJE) — Cornell CS 3110 · Michael Clarkson · 7 min
- [Closures](https://www.youtube.com/watch?v=Y0V_92x5J-Q) — Cornell CS 3110 · Michael Clarkson · 8 min
- [Lexical vs Dynamic Scope](https://www.youtube.com/watch?v=s9kiXx0cSb4) — Cornell CS 3110 · Michael Clarkson · 2 min
- [Type Checking](https://www.youtube.com/watch?v=_whuqDIWiO0) — Cornell CS 3110 · Michael Clarkson · 6 min
- [Type Safety](https://www.youtube.com/watch?v=MrmEIbDOfnk) — Cornell CS 3110 · Michael Clarkson · 6 min
- [Hindley-Milner Type Inference](https://www.youtube.com/watch?v=_yDo9Q9EOHY) — Cornell CS 3110 · Michael Clarkson · 8 min
- [Intuition for Unification](https://www.youtube.com/watch?v=o1wT8FC9hpE) — Cornell CS 3110 · Michael Clarkson · 7 min
- [A Worked Example of Type Inference](https://www.youtube.com/watch?v=trmq3wYcUxU) — Cornell CS 3110 · Michael Clarkson · 13 min

*2 h 43 min of video this week (≈ 2 h 10 min at 1.25×)*

- **Do:** Turn the parser into an interpreter with variables and constant folding; rewrite 3 loops with map, filter and functools.reduce.

### Computer networks (Kurose) — weeks 65–66 (§8)

- [Kurose & Ross resources and Wireshark labs](https://gaia.cs.umass.edu/kurose_ross/)

<a id="week-65"></a>

#### Week 65 · part 1 of 2 · §8

- [1.1 Introduction (reposted) - What is the Internet](https://www.youtube.com/watch?v=74sEFYBBRAY) — Jim Kurose · 14 min
- [1.2 The network edge](https://www.youtube.com/watch?v=k8NmM-hImBU) — Jim Kurose · 16 min
- [1.3 The network core](https://www.youtube.com/watch?v=f1nUcCdQJ8Y) — Jim Kurose · 19 min
- [1.4 Performance](https://www.youtube.com/watch?v=hm1y4LsphQQ) — Jim Kurose · 14 min
- [1.5 Layering, encapsulation](https://www.youtube.com/watch?v=IZ_PnVXtMeY) — Jim Kurose · 11 min
- [2.1 Principles of the Application Layer](https://www.youtube.com/watch?v=abeupgK5z48) — Jim Kurose · 24 min
- [2.2 The Web and HTTP (part 1)](https://www.youtube.com/watch?v=S9GEPaQ1lFs) — Jim Kurose · 18 min
- [2.2 The Web and HTTP part 2](https://www.youtube.com/watch?v=4M39gEPWPYs) — Jim Kurose · 14 min
- [2.4 The Domain Name System (DNS)](https://www.youtube.com/watch?v=6lRcMh5Yphg) — Jim Kurose · 19 min
- [2.7 Socket programming](https://www.youtube.com/watch?v=_iHMMo7SDfQ) — Jim Kurose · 21 min

*2 h 50 min of video this week (≈ 2 h 16 min at 1.25×)*

- **Do:** Run curl -v, dig and traceroute against a few websites and explain each line; inspect HTTP and HTTPS requests in your browser's developer tools.

<a id="week-66"></a>

#### Week 66 · part 2 of 2 · §8

- [3.1 Introduction and Transport-layer Services](https://www.youtube.com/watch?v=lAvhH0XJLNE) — Jim Kurose · 9 min
- [3.2 Transport layer multiplexing and demultiplexing](https://www.youtube.com/watch?v=CekW6ipRrGA) — Jim Kurose · 14 min
- [3.3 Connectionless Transport: UDP](https://www.youtube.com/watch?v=VjBDgcNno-Q) — Jim Kurose · 12 min
- [3.4-1 Principles of Reliable Data Transfer (Part 1)](https://www.youtube.com/watch?v=nyUHUtmxWg0) — Jim Kurose · 24 min
- [3.5-2 TCP Reliability, Flow Control, and Congestion Control (part 2/2)](https://www.youtube.com/watch?v=E4I6t0mI_is) — Jim Kurose · 12 min
- [3.5-1 TCP Reliability, Flow Control, and Connection Management](https://www.youtube.com/watch?v=UYJP-6mhF6E) — Jim Kurose · 14 min
- [3 7 TCP Congestion Control](https://www.youtube.com/watch?v=cIHiSR4j3g4) — Jim Kurose · 22 min
- [4.1 Introduction to the Network Layer](https://www.youtube.com/watch?v=olbr3WZwrdU) — Jim Kurose · 16 min
- [4.3 The Internet Protocol, part 1](https://www.youtube.com/watch?v=sdIpLuIR1ZY) — Jim Kurose · 30 min
- [4.3 The Internet Protocol, part 2](https://www.youtube.com/watch?v=H9DivCEFuUg) — Jim Kurose · 21 min

*2 h 55 min of video this week (≈ 2 h 20 min at 1.25×)*

- **Do:** Write a TCP echo server and client with Python sockets, then a UDP version; capture the TCP three-way handshake in Wireshark.

### Operating systems (UC Berkeley CS162) — weeks 67–69 (§8)

- [Operating Systems: Three Easy Pieces (free book)](https://pages.cs.wisc.edu/~remzi/OSTEP/)

<a id="week-67"></a>

#### Week 67 · part 1 of 3 · §8

- [Lecture 1: What is an Operating System?](https://www.youtube.com/watch?v=pPzVV2kkGHc) — UC Berkeley CS162 · John Kubiatowicz · 1 h 23 min
- [Lecture 2: Four Fundamental OS Concepts](https://www.youtube.com/watch?v=4FpG1DcvHzc) — UC Berkeley CS162 · John Kubiatowicz · 1 h 22 min

*2 h 45 min of video this week (≈ 2 h 12 min at 1.25×)*

- **Do:** Write a C program that forks, execs and waits for a child process; read your process's entries under /proc.

<a id="week-68"></a>

#### Week 68 · part 2 of 3 · §8

- [Lecture 3: Abstractions 1: Threads and Processes](https://www.youtube.com/watch?v=QSep-J6vtdc) — UC Berkeley CS162 · John Kubiatowicz · 1 h 28 min
- [Lecture 6: Synchronization 1: Concurrency and Mutual Exclusion](https://www.youtube.com/watch?v=5uyGn147rr0) — UC Berkeley CS162 · John Kubiatowicz · 1 h 30 min

*2 h 58 min of video this week (≈ 2 h 23 min at 1.25×)*

- **Do:** Create a race condition with two threads incrementing a counter, then fix it with a mutex; write a producer–consumer queue with a condition variable.

<a id="week-69"></a>

#### Week 69 · part 3 of 3 · §8

- [Lecture 13: Memory 1: Address Translation and Virtual Memory](https://www.youtube.com/watch?v=1SJeLcI8otk) — UC Berkeley CS162 · John Kubiatowicz · 1 h 29 min
- [Lecture 14: Memory 2: Virtual Memory (Con't), Caching and TLBs](https://www.youtube.com/watch?v=aaCeY4YCCmM) — UC Berkeley CS162 · John Kubiatowicz · 1 h 25 min

*2 h 53 min of video this week (≈ 2 h 19 min at 1.25×)*

- **Do:** Translate a virtual address through a two-level page table by hand; measure a program's page faults with /usr/bin/time -v.

### Databases (CMU 15-445) — weeks 70–71 (§8)

- [CMU 15-445 course site (homework & projects)](https://15445.courses.cs.cmu.edu/)

<a id="week-70"></a>

#### Week 70 · part 1 of 2 · §8

- [Lecture 01: Relational Model & Algebra](https://www.youtube.com/watch?v=APqWIjtzNGE) — CMU 15-445 Databases · 1 h 24 min
- [Lecture 02: Modern SQL](https://www.youtube.com/watch?v=MzigBKf84aY) — CMU 15-445 Databases · 1 h 19 min

*2 h 42 min of video this week (≈ 2 h 10 min at 1.25×)*

- **Do:** Write 20 SQL queries with joins, GROUP BY and window functions in SQLite or PostgreSQL (the CMU 15-445 SQL homework is ideal).

<a id="week-71"></a>

#### Week 71 · part 2 of 2 · §8

- [Lecture 08: Tree Indexes: B+Trees](https://www.youtube.com/watch?v=scUtG_6M_lU) — CMU 15-445 Databases · 1 h 22 min
- [Lecture 09: Vector Indexes, Inverted Indexes, Filters, Tries](https://www.youtube.com/watch?v=foMMYyycRgk) — CMU 15-445 Databases · 1 h 21 min

*2 h 43 min of video this week (≈ 2 h 11 min at 1.25×)*

- **Do:** Insert keys into an order-3 B+tree by hand; build a vector index with FAISS or pgvector and compare exact and approximate search.

### Distributed systems (Martin Kleppmann) — weeks 72–73 (§8)

- [Kleppmann’s distributed-systems notes (PDF)](https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf)
- [Raft visualisation](https://raft.github.io/)

<a id="week-72"></a>

#### Week 72 · part 1 of 2 · §8

- [1.1: Introduction](https://www.youtube.com/watch?v=UEAMfLPZZhE) — Martin Kleppmann · Cambridge · 15 min
- [1.2: Computer networking](https://www.youtube.com/watch?v=1F3DEq8ML1U) — Martin Kleppmann · Cambridge · 13 min
- [1.3: RPC (Remote Procedure Call)](https://www.youtube.com/watch?v=S2osKiqQG9s) — Martin Kleppmann · Cambridge · 20 min
- [2.1: The two generals problem](https://www.youtube.com/watch?v=MDuWnzVnfpI) — Martin Kleppmann · Cambridge · 12 min
- [2.2: The Byzantine generals problem](https://www.youtube.com/watch?v=LoGx_ldRBU0) — Martin Kleppmann · Cambridge · 11 min
- [2.3: System models](https://www.youtube.com/watch?v=y8f7ZG_UnGI) — Martin Kleppmann · Cambridge · 21 min
- [2.4: Fault tolerance](https://www.youtube.com/watch?v=43TDfUNsM3E) — Martin Kleppmann · Cambridge · 8 min
- [3.1: Physical time](https://www.youtube.com/watch?v=FQ_2N3AQu0M) — Martin Kleppmann · Cambridge · 21 min
- [3.2: Clock synchronisation](https://www.youtube.com/watch?v=mAyW-4LeXZo) — Martin Kleppmann · Cambridge · 16 min
- [3.3: Causality and happens-before](https://www.youtube.com/watch?v=OKHIdpOAxto) — Martin Kleppmann · Cambridge · 16 min
- [4.1: Logical time](https://www.youtube.com/watch?v=x-D8iFU1d-o) — Martin Kleppmann · Cambridge · 24 min

*2 h 56 min of video this week (≈ 2 h 21 min at 1.25×)*

- **Do:** Read Kleppmann's lecture notes, sections 1–3; implement Lamport clocks for 3 simulated processes in Python.

<a id="week-73"></a>

#### Week 73 · part 2 of 2 · §8

- [4.2: Broadcast ordering](https://www.youtube.com/watch?v=A8oamrHf_cQ) — Martin Kleppmann · Cambridge · 16 min
- [4.3: Broadcast algorithms](https://www.youtube.com/watch?v=77qpCahU3fo) — Martin Kleppmann · Cambridge · 14 min
- [5.1: Replication](https://www.youtube.com/watch?v=mBUCF1WGI_I) — Martin Kleppmann · Cambridge · 25 min
- [5.2: Quorums](https://www.youtube.com/watch?v=uNxl3BFcKSA) — Martin Kleppmann · Cambridge · 10 min
- [5.3: State machine replication](https://www.youtube.com/watch?v=mlWOQuO55PE) — Martin Kleppmann · Cambridge · 10 min
- [6.1: Consensus](https://www.youtube.com/watch?v=rN6ma561tak) — Martin Kleppmann · Cambridge · 18 min
- [6.2: Raft](https://www.youtube.com/watch?v=uXEYuDwm7e4) — Martin Kleppmann · Cambridge · 38 min
- [7.1: Two-phase commit](https://www.youtube.com/watch?v=-_rdWB9hN1c) — Martin Kleppmann · Cambridge · 19 min
- [7.2: Linearizability](https://www.youtube.com/watch?v=noUNH3jDLC0) — Martin Kleppmann · Cambridge · 19 min
- [7.3: Eventual consistency](https://www.youtube.com/watch?v=9uCP3qHNbWw) — Martin Kleppmann · Cambridge · 15 min

*3 h 4 min of video this week (≈ 2 h 27 min at 1.25×)*

- **Do:** Step through the Raft visualisation; write a quorum read/write simulator with 5 replicas and test what happens when 2 fail.

<a id="phase-ml"></a>

## Classical machine learning

*Part 3 · Classical ML · §10, §11, §12, §14 · weeks 74–93 (20 weeks)*

**Deliverable:** Four finished projects: house-price prediction, a spam classifier, customer segmentation and fraud/anomaly detection, tracked with MLflow or W&B.

Andrew Ng for the first models, StatQuest for every algorithm, Stanford CS229 for the maths, Data School for scikit-learn.

### What ML is; linear & logistic regression (Andrew Ng) — weeks 74–75 (§10–11)

_Andrew Ng’s Machine Learning Specialization lessons are on YouTube with generic titles; this plan labels each one. The notebooks are free if you audit the course on Coursera._

- [Machine Learning Specialization (audit free)](https://www.coursera.org/specializations/machine-learning-introduction)

<a id="week-74"></a>

#### Week 74 · part 1 of 2 · §10–11

- [Andrew Ng ML Specialization · Course 1 W1 · Welcome](https://www.youtube.com/watch?v=vStJoetOxJg) — DeepLearning.AI · Andrew Ng · 3 min
- [Andrew Ng ML Specialization · Course 1 W1 · Applications of machine learning](https://www.youtube.com/watch?v=wiNXzydta4c) — DeepLearning.AI · Andrew Ng · 4 min
- [Andrew Ng ML Specialization · Course 1 W1 · What is machine learning?](https://www.youtube.com/watch?v=XtlwSmJfUs4) — DeepLearning.AI · Andrew Ng · 5 min
- [Andrew Ng ML Specialization · Course 1 W1 · Supervised learning, part 1](https://www.youtube.com/watch?v=sca5rQ9x1cA) — DeepLearning.AI · Andrew Ng · 7 min
- [Andrew Ng ML Specialization · Course 1 W1 · Supervised learning, part 2](https://www.youtube.com/watch?v=hh6gE0LxfO8) — DeepLearning.AI · Andrew Ng · 7 min
- [Andrew Ng ML Specialization · Course 1 W1 · Unsupervised learning, part 1](https://www.youtube.com/watch?v=gG_wI_uGfIE) — DeepLearning.AI · Andrew Ng · 9 min
- [Andrew Ng ML Specialization · Course 1 W1 · Unsupervised learning, part 2](https://www.youtube.com/watch?v=_0bhZBqtCCs) — DeepLearning.AI · Andrew Ng · 4 min
- [Andrew Ng ML Specialization · Course 1 W1 · Jupyter notebooks](https://www.youtube.com/watch?v=6dTL76DWYQU) — DeepLearning.AI · Andrew Ng · 4 min
- [Andrew Ng ML Specialization · Course 1 W1 · Linear regression model, part 1](https://www.youtube.com/watch?v=dLc-lfEEYss) — DeepLearning.AI · Andrew Ng · 10 min
- [Andrew Ng ML Specialization · Course 1 W1 · Linear regression model, part 2](https://www.youtube.com/watch?v=KWULpBYzIYk) — DeepLearning.AI · Andrew Ng · 7 min
- [Andrew Ng ML Specialization · Course 1 W1 · Cost function formula](https://www.youtube.com/watch?v=CFN5zHzEuGY) — DeepLearning.AI · Andrew Ng · 9 min
- [Andrew Ng ML Specialization · Course 1 W1 · Cost function intuition](https://www.youtube.com/watch?v=peNRqkfukYY) — DeepLearning.AI · Andrew Ng · 16 min
- [Andrew Ng ML Specialization · Course 1 W1 · Visualizing the cost function](https://www.youtube.com/watch?v=bFNz2u0hl9E) — DeepLearning.AI · Andrew Ng · 9 min
- [Andrew Ng ML Specialization · Course 1 W1 · Visualization examples](https://www.youtube.com/watch?v=L5INhX5cbWU) — DeepLearning.AI · Andrew Ng · 6 min
- [Andrew Ng ML Specialization · Course 1 W1 · Gradient descent](https://www.youtube.com/watch?v=WtlvKq_zxPI) — DeepLearning.AI · Andrew Ng · 8 min
- [Andrew Ng ML Specialization · Course 1 W1 · Implementing gradient descent](https://www.youtube.com/watch?v=w_2vCijLiiM) — DeepLearning.AI · Andrew Ng · 10 min
- [Andrew Ng ML Specialization · Course 1 W1 · Gradient descent intuition](https://www.youtube.com/watch?v=PKm61nrqpCA) — DeepLearning.AI · Andrew Ng · 7 min
- [Andrew Ng ML Specialization · Course 1 W1 · Learning rate](https://www.youtube.com/watch?v=k0h8emRAAHE) — DeepLearning.AI · Andrew Ng · 9 min
- [Andrew Ng ML Specialization · Course 1 W1 · Gradient descent for linear regression](https://www.youtube.com/watch?v=RGL_XUjPkGo) — DeepLearning.AI · Andrew Ng · 7 min
- [Andrew Ng ML Specialization · Course 1 W1 · Running gradient descent](https://www.youtube.com/watch?v=tHDDbqYfflM) — DeepLearning.AI · Andrew Ng · 6 min
- [Andrew Ng ML Specialization · Course 1 W2 · Multiple features](https://www.youtube.com/watch?v=jXg0vU0y1ak) — DeepLearning.AI · Andrew Ng · 10 min
- [Andrew Ng ML Specialization · Course 1 W2 · Vectorization, part 1](https://www.youtube.com/watch?v=U6zuBcmLxSg) — DeepLearning.AI · Andrew Ng · 7 min
- [Andrew Ng ML Specialization · Course 1 W2 · Vectorization, part 2](https://www.youtube.com/watch?v=uvTL1N02f04) — DeepLearning.AI · Andrew Ng · 7 min

*2 h 51 min of video this week (≈ 2 h 17 min at 1.25×)*

- **Do:** Implement linear regression with gradient descent in NumPy (cost function, gradient, learning-rate plot); do the Course 1 optional labs.

<a id="week-75"></a>

#### Week 75 · part 2 of 2 · §10–11

- [Andrew Ng ML Specialization · Course 1 W2 · Gradient descent for multiple linear regression](https://www.youtube.com/watch?v=YjpCQof9tI8) — DeepLearning.AI · Andrew Ng · 8 min
- [Andrew Ng ML Specialization · Course 1 W2 · Feature scaling, part 1](https://www.youtube.com/watch?v=YVtP5UGdgXg) — DeepLearning.AI · Andrew Ng · 7 min
- [Andrew Ng ML Specialization · Course 1 W2 · Feature scaling, part 2](https://www.youtube.com/watch?v=gmJqLGrUscg) — DeepLearning.AI · Andrew Ng · 8 min
- [Andrew Ng ML Specialization · Course 1 W2 · Checking gradient descent for convergence](https://www.youtube.com/watch?v=5g4H5_gsTpU) — DeepLearning.AI · Andrew Ng · 6 min
- [Andrew Ng ML Specialization · Course 1 W2 · Choosing the learning rate](https://www.youtube.com/watch?v=P_9hNBVRldM) — DeepLearning.AI · Andrew Ng · 6 min
- [Andrew Ng ML Specialization · Course 1 W2 · Feature engineering](https://www.youtube.com/watch?v=ecOdZlY9jsQ) — DeepLearning.AI · Andrew Ng · 3 min
- [Andrew Ng ML Specialization · Course 1 W2 · Polynomial regression](https://www.youtube.com/watch?v=IFkRKJ5iBDE) — DeepLearning.AI · Andrew Ng · 6 min
- [Andrew Ng ML Specialization · Course 1 W3 · Motivations (classification)](https://www.youtube.com/watch?v=p-ltr1C7u2o) — DeepLearning.AI · Andrew Ng · 10 min
- [Andrew Ng ML Specialization · Course 1 W3 · Logistic regression](https://www.youtube.com/watch?v=xuTiAW0OR40) — DeepLearning.AI · Andrew Ng · 10 min
- [Andrew Ng ML Specialization · Course 1 W3 · Decision boundary](https://www.youtube.com/watch?v=0az8RjxLLPQ) — DeepLearning.AI · Andrew Ng · 11 min
- [Andrew Ng ML Specialization · Course 1 W3 · Cost function for logistic regression](https://www.youtube.com/watch?v=vq4Ie5xWhww) — DeepLearning.AI · Andrew Ng · 12 min
- [Andrew Ng ML Specialization · Course 1 W3 · Simplified cost function for logistic regression](https://www.youtube.com/watch?v=YkTcK_LXAxw) — DeepLearning.AI · Andrew Ng · 6 min
- [Andrew Ng ML Specialization · Course 1 W3 · Gradient descent implementation](https://www.youtube.com/watch?v=6SZUnXEHCns) — DeepLearning.AI · Andrew Ng · 7 min
- [Andrew Ng ML Specialization · Course 1 W3 · The problem of overfitting](https://www.youtube.com/watch?v=8upNQi-40Q8) — DeepLearning.AI · Andrew Ng · 12 min
- [Andrew Ng ML Specialization · Course 1 W3 · Addressing overfitting](https://www.youtube.com/watch?v=1kgcON0Eauc) — DeepLearning.AI · Andrew Ng · 8 min
- [Andrew Ng ML Specialization · Course 1 W3 · Cost function with regularization](https://www.youtube.com/watch?v=NIiZZY7nlfU) — DeepLearning.AI · Andrew Ng · 9 min
- [Andrew Ng ML Specialization · Course 1 W3 · Regularized linear regression](https://www.youtube.com/watch?v=jhrrw8Iuus0) — DeepLearning.AI · Andrew Ng · 9 min
- [Andrew Ng ML Specialization · Course 1 W3 · Regularized logistic regression](https://www.youtube.com/watch?v=NhZXRzH2y-E) — DeepLearning.AI · Andrew Ng · 6 min
- [Polynomial regression](https://www.youtube.com/watch?v=QptI-vDle8Y) — Mike X Cohen · 9 min
- [R-squared](https://www.youtube.com/watch?v=2AQKmw14mHM) — StatQuest · 11 min
- [Multiple Regression](https://www.youtube.com/watch?v=zITIFTsivN8) — StatQuest · 5 min

*2 h 46 min of video this week (≈ 2 h 13 min at 1.25×)*

- **Do:** Implement multiple and polynomial regression with feature scaling, then regularised logistic regression from scratch; compare with scikit-learn.

### Data, features, validation, metrics & tuning — weeks 76–79 (§10)

- [scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html)
- [Optuna](https://optuna.org/)

<a id="week-76"></a>

#### Week 76 · part 1 of 4 · §10

- [Setting up Python for machine learning: scikit-learn and Jupyter Notebook](https://www.youtube.com/watch?v=IsXXlYVBt1M) — Data School · 15 min
- [Getting started in scikit-learn with the famous iris dataset](https://www.youtube.com/watch?v=hd1W4CyPX58) — Data School · 15 min
- [Training a machine learning model with scikit-learn](https://www.youtube.com/watch?v=RlQuVL6-qe8) — Data School · 20 min
- [Comparing machine learning models in scikit-learn](https://www.youtube.com/watch?v=0pP4EwWJgIU) — Data School · 27 min
- [Train/Dev/Test Sets](https://www.youtube.com/watch?v=1waHlpKiNyY) — DeepLearning.AI · Andrew Ng · 12 min
- [Bias/Variance](https://www.youtube.com/watch?v=SjQyLhQIXSM) — DeepLearning.AI · Andrew Ng · 9 min
- [Basic Recipe for Machine Learning](https://www.youtube.com/watch?v=C1N_PDHuJ6Q) — DeepLearning.AI · Andrew Ng · 6 min
- [Regularization](https://www.youtube.com/watch?v=6g0t3Phly2M) — DeepLearning.AI · Andrew Ng · 10 min
- [Why Regularization Reduces Overfitting](https://www.youtube.com/watch?v=NyG-7nRpsW8) — DeepLearning.AI · Andrew Ng · 7 min

*2 h 1 min of video this week (≈ 1 h 37 min at 1.25×)*

- **Do:** Train KNN and logistic regression on the Iris dataset with scikit-learn and a train/validation/test split.

<a id="week-77"></a>

#### Week 77 · part 2 of 4 · §10

- [Lecture 08 - Bias-Variance Tradeoff](https://www.youtube.com/watch?v=zrEyxfl2-a8) — Caltech · Yaser Abu-Mostafa · 1 h 17 min
- [A Gentle Introduction to Machine Learning](https://www.youtube.com/watch?v=Gv9_4yMHFhI) — StatQuest · 13 min
- [Machine Learning Fundamentals: Cross Validation](https://www.youtube.com/watch?v=fSytzGwwBVw) — StatQuest · 6 min
- [Machine Learning Fundamentals: The Confusion Matrix](https://www.youtube.com/watch?v=Kdsp6soqA7o) — StatQuest · 7 min
- [Machine Learning Fundamentals: Sensitivity and Specificity](https://www.youtube.com/watch?v=vP06aMoz4v8) — StatQuest · 12 min
- [Machine Learning Fundamentals: Bias and Variance](https://www.youtube.com/watch?v=EuBBz3bI-aA) — StatQuest · 7 min
- [ROC and AUC](https://www.youtube.com/watch?v=4jRBRDbJemM) — StatQuest · 16 min

*2 h 18 min of video this week (≈ 1 h 50 min at 1.25×)*

- **Do:** Plot training and validation error as model complexity grows to see bias and variance; compute a confusion matrix, precision, recall, F1 and ROC-AUC by hand and with sklearn.metrics.

<a id="week-78"></a>

#### Week 78 · part 3 of 4 · §10

- [Regularization Part 1: Ridge (L2) Regression](https://www.youtube.com/watch?v=Q81RR3yKn30) — StatQuest · 20 min
- [Regularization Part 2: Lasso (L1) Regression](https://www.youtube.com/watch?v=NGf0voTMlcs) — StatQuest · 8 min
- [Ridge vs Lasso Regression, Visualized](https://www.youtube.com/watch?v=Xm2C_gTAl8c) — StatQuest · 9 min
- [Regularization Part 3: Elastic Net Regression](https://www.youtube.com/watch?v=1dKRdX9bfIo) — StatQuest · 5 min
- [Feature Engineering for ML - Dmitry Larko, H2O.ai](https://www.youtube.com/watch?v=wcFdmQSX6hM) — H2O.ai · 20 min
- [Use "fit_transform" on training data, but "transform" (only) on testing/new data](https://www.youtube.com/watch?v=6as06vtXNL8) — Data School · 4 min
- [Use ColumnTransformer to apply different preprocessing to different columns](https://www.youtube.com/watch?v=NGq8wnH5VSo) — Data School · 3 min
- [Lecture 8 - Data Splits, Models & Cross-Validation \| Stanford CS229: Machine Learning (Autumn 2018)](https://www.youtube.com/watch?v=rjbkWSTjHzM) — Stanford CS229 · 1 h 23 min

*2 h 34 min of video this week (≈ 2 h 3 min at 1.25×)*

- **Do:** Build a scikit-learn Pipeline with a ColumnTransformer (imputation, scaling, one-hot encoding) and Ridge, Lasso and Elastic Net; see which coefficients Lasso sets to zero. Find one data leak in a notebook and fix it.

<a id="week-79"></a>

#### Week 79 · part 4 of 4 · §10

- [Complete Guide to Cross Validation](https://www.youtube.com/watch?v=-8s9KuNo5SA) — Rob Mulla · 30 min
- [How to evaluate a classifier in scikit-learn](https://www.youtube.com/watch?v=85dtiMz9tSo) — Data School · 55 min
- [How to find the best model parameters in scikit-learn](https://www.youtube.com/watch?v=Gol_qOgRqfA) — Data School · 28 min
- [Mastering Hyperparameter Tuning with Optuna: Boost Your Machine Learning Models!](https://www.youtube.com/watch?v=t-INgABWULw) — Ryan & Matt Data Science · 28 min

*2 h 21 min of video this week (≈ 1 h 52 min at 1.25×)*

- **Do:** Tune a model with GridSearchCV and then with Optuna, using stratified k-fold cross-validation.

### Supervised learning: NB, KNN, trees, forests, boosting, SVM — weeks 80–87 (§11)

- [Kaggle: House Prices competition](https://www.kaggle.com/competitions/house-prices-advanced-regression-techniques)
- [UCI SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)

<a id="week-80"></a>

#### Week 80 · part 1 of 8 · §11

- [Naive Bayes](https://www.youtube.com/watch?v=O2L2Uv9pdDA) — StatQuest · 15 min
- [Gaussian Naive Bayes](https://www.youtube.com/watch?v=H3EjCKtlVog) — StatQuest · 9 min
- [StatQuest: K-nearest neighbors](https://www.youtube.com/watch?v=HVXime0nQeI) — StatQuest · 6 min
- [Decision and Classification Trees](https://www.youtube.com/watch?v=_L39rN6gz7Y) — StatQuest · 18 min
- [StatQuest: Decision Trees, Part 2 - Feature Selection and Missing Data](https://www.youtube.com/watch?v=wpNl-JwwplA) — StatQuest · 5 min
- [Regression Trees](https://www.youtube.com/watch?v=g9c66TUylZ4) — StatQuest · 23 min
- [How to Prune Regression Trees](https://www.youtube.com/watch?v=D0efHEJsfHo) — StatQuest · 16 min
- [One-Hot, Label, Target and K-Fold Target Encoding](https://www.youtube.com/watch?v=589nCGeWG1w) — StatQuest · 15 min
- [StatQuest: Random Forests Part 1 - Building, Using and Evaluating](https://www.youtube.com/watch?v=J4Wdy0Wc_xQ) — StatQuest · 10 min
- [StatQuest: Random Forests Part 2: Missing data and clustering](https://www.youtube.com/watch?v=mIlw5j3WyVk) — StatQuest · 11 min

*2 h 8 min of video this week (≈ 1 h 43 min at 1.25×)*

- **Do:** Train Naive Bayes, KNN, a decision tree and a random forest on the same dataset; draw the tree with sklearn.tree.plot_tree.

<a id="week-81"></a>

#### Week 81 · part 2 of 8 · §11

- [AdaBoost](https://www.youtube.com/watch?v=LsK-xG1cLYA) — StatQuest · 21 min
- [Gradient Boost Part 1 (of 4): Regression Main Ideas](https://www.youtube.com/watch?v=3CC4N4z3GJc) — StatQuest · 16 min
- [Gradient Boost Part 2 (of 4): Regression Details](https://www.youtube.com/watch?v=2xudPOBz-vs) — StatQuest · 27 min
- [Gradient Boost Part 3 (of 4): Classification](https://www.youtube.com/watch?v=jxuNLH5dXCs) — StatQuest · 17 min
- [Gradient Boost Part 4 (of 4): Classification Details](https://www.youtube.com/watch?v=StWY5QWMXCw) — StatQuest · 37 min
- [XGBoost Part 1 (of 4): Regression](https://www.youtube.com/watch?v=OtD8wVaFm6E) — StatQuest · 26 min

*2 h 23 min of video this week (≈ 1 h 55 min at 1.25×)*

- **Do:** Implement gradient boosting for regression from scratch with small scikit-learn trees; compare it with GradientBoostingRegressor.

<a id="week-82"></a>

#### Week 82 · part 3 of 8 · §11

- [XGBoost Part 2 (of 4): Classification](https://www.youtube.com/watch?v=8b1JEDvenQU) — StatQuest · 25 min
- [XGBoost Part 3 (of 4): Mathematical Details](https://www.youtube.com/watch?v=ZVFeW798-2I) — StatQuest · 27 min
- [XGBoost Part 4 (of 4): Crazy Cool Optimizations](https://www.youtube.com/watch?v=oRrKeUCEbq8) — StatQuest · 24 min
- [XGBoost in Python from Start to Finish](https://www.youtube.com/watch?v=GrJP9FLV3FE) — StatQuest · 57 min
- [CatBoost Part 1: Ordered Target Encoding](https://www.youtube.com/watch?v=KXOTSkPL2X4) — StatQuest · 9 min

*2 h 22 min of video this week (≈ 1 h 54 min at 1.25×)*

- **Do:** Train XGBoost, LightGBM and CatBoost on one tabular dataset and compare accuracy and training time.

<a id="week-83"></a>

#### Week 83 · part 4 of 8 · §11

- [CatBoost Part 2: Building and Using Trees](https://www.youtube.com/watch?v=3Bg2XRFOTzg) — StatQuest · 16 min
- [Support Vector Machines Part 1 (of 3): Main Ideas](https://www.youtube.com/watch?v=efR1C6CvhmE) — StatQuest · 21 min
- [Support Vector Machines Part 2: The Polynomial Kernel (Part 2 of 3)](https://www.youtube.com/watch?v=Toet3EiSFcM) — StatQuest · 7 min
- [Support Vector Machines Part 3: The Radial (RBF) Kernel (Part 3 of 3)](https://www.youtube.com/watch?v=Qc5IyLW_hns) — StatQuest · 16 min
- [Support Vector Machines in Python from Start to Finish.](https://www.youtube.com/watch?v=8A7L0GsBiLQ) — StatQuest · 45 min
- [Lecture 9 - Decision Trees and Ensemble Methods \| Stanford CS229: Machine Learning (Autumn 2018)](https://www.youtube.com/watch?v=wr9gUr-eWdA) — Stanford CS229 · 40 min · watch 0:00 → 40:00

*2 h 25 min of video this week (≈ 1 h 56 min at 1.25×)*

- **Do:** Train SVMs with linear, polynomial and RBF kernels on make_moons; plot the decision boundaries for several C and gamma values.

<a id="week-84"></a>

#### Week 84 · part 5 of 8 · §11

- [Lecture 9 - Decision Trees and Ensemble Methods \| Stanford CS229: Machine Learning (Autumn 2018)](https://www.youtube.com/watch?v=wr9gUr-eWdA&t=2400s) — Stanford CS229 · 41 min · watch 40:00 → 1:20:41
- [Time Series Forecasting with XGBoost - Use python and machine learning to predict energy consumption](https://www.youtube.com/watch?v=vV12dGe_Fho) — Rob Mulla · 23 min
- [Advanced boosting: XGBoost, CatBoost, LightGBM — Pedram Jahangiry](https://www.youtube.com/watch?v=0YRg9DVl0AI) — Pedram Jahangiry · 46 min
- [Shapley Values : Data Science Concepts](https://www.youtube.com/watch?v=NBg7YirBTN8) — ritvikmath · 15 min
- [Partial Dependence Plots (Opening the Black Box)](https://www.youtube.com/watch?v=uQQa3wQgG_s) — ritvikmath · 11 min
- [Permutation Feature Importance \| Machine Learning Interpretability](https://www.youtube.com/watch?v=yF6nCOGcCuA) — Soledad Galli \| Data Scientist @ Train in Data · 4 min

*2 h 20 min of video this week (≈ 1 h 52 min at 1.25×)*

- **Do:** Forecast a time series with lag features, XGBoost and TimeSeriesSplit; explain a model with SHAP values, partial-dependence plots and permutation importance.

<a id="week-85"></a>

#### Week 85 · part 6 of 8 · §11 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 1 — house-price prediction (week 1 of 2): Kaggle ‘House Prices’. Explore the data, handle missing values, engineer features, and set a cross-validated linear-regression baseline.

<a id="week-86"></a>

#### Week 86 · part 7 of 8 · §11 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 1 — house-price prediction (week 2 of 2): try Ridge, Lasso, a random forest and XGBoost/LightGBM; tune with Optuna; explain the final model with SHAP; submit to Kaggle and write a README with your results.

<a id="week-87"></a>

#### Week 87 · part 8 of 8 · §11 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 2 — spam classifier: UCI SMS Spam Collection. Bag-of-words or TF-IDF features (scikit-learn’s CountVectorizer/TfidfVectorizer) with Naive Bayes and logistic regression; report precision, recall and a confusion matrix; wrap the model in a small command-line or Streamlit app.

### Unsupervised learning, anomaly detection & association rules — weeks 88–92 (§12)

_Andrew Ng’s anomaly-detection lecture is a re-upload of his Stanford machine-learning course._

- [UCI Online Retail dataset](https://archive.ics.uci.edu/dataset/352/online+retail)
- [Kaggle: Credit Card Fraud Detection](https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud)

<a id="week-88"></a>

#### Week 88 · part 1 of 5 · §12

- [StatQuest: K-means clustering](https://www.youtube.com/watch?v=4b5d3muPQmA) — StatQuest · 8 min
- [StatQuest: Hierarchical Clustering](https://www.youtube.com/watch?v=7xHsRkOdVwo) — StatQuest · 11 min
- [Clustering with DBSCAN](https://www.youtube.com/watch?v=RDZUdRSDOok) — StatQuest · 10 min
- [Clustering (4): Gaussian Mixture Models and EM](https://www.youtube.com/watch?v=qMTuMa86NzU) — Alexander Ihler · 17 min
- [Lecture 13 - Expectation-Maximization Algorithms \| Stanford CS229: Machine Learning (Autumn 2018)](https://www.youtube.com/watch?v=rVfZHWTwXSA) — Stanford CS229 · 1 h 21 min
- [StatQuest: t-SNE](https://www.youtube.com/watch?v=NEaUSP4YerM) — StatQuest · 12 min

*2 h 19 min of video this week (≈ 1 h 51 min at 1.25×)*

- **Do:** Cluster one dataset with k-means (choose k with the elbow and silhouette), hierarchical clustering, DBSCAN and a Gaussian mixture; visualise the clusters with PCA and t-SNE.

<a id="week-89"></a>

#### Week 89 · part 2 of 5 · §12

- [UMAP Dimension Reduction, Main Ideas](https://www.youtube.com/watch?v=eN0wFzBA4Sc) — StatQuest with Josh Starmer · 19 min
- [Anomaly detection — Andrew Ng, Stanford ML lecture 15](https://www.youtube.com/watch?v=UqqPm-Q4aMo) — Machine Learning and AI · 1 h 31 min
- [Isolation Forests: Identify Outliers in Data](https://www.youtube.com/watch?v=Y1x51i1936M) — Elder Research, a MANTECH company · 5 min
- [Apriori Algorithm Association Rule Learning](https://www.youtube.com/watch?v=T3Pd_3QP9J4) — Super Data Science · 19 min

*2 h 13 min of video this week (≈ 1 h 46 min at 1.25×)*

- **Do:** Implement Andrew Ng's Gaussian anomaly detector and compare it with IsolationForest; reduce the same data with UMAP; mine association rules on a groceries dataset with mlxtend's apriori.

<a id="week-90"></a>

#### Week 90 · part 3 of 5 · §12 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 3 — customer segmentation: UCI ‘Online Retail’. Build RFM features (recency, frequency, monetary value), cluster with k-means and a Gaussian mixture, describe each segment and suggest one action for each.

<a id="week-91"></a>

#### Week 91 · part 4 of 5 · §12 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 4 — fraud/anomaly detection (week 1 of 2): Kaggle ‘Credit Card Fraud Detection’. Baselines: IsolationForest, a Gaussian anomaly model and class-weighted logistic regression. Measure precision–recall AUC, not accuracy.

<a id="week-92"></a>

#### Week 92 · part 5 of 5 · §12 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 4 — fraud/anomaly detection (week 2 of 2): XGBoost with class weights or SMOTE; tune the decision threshold for a target recall; write up how much fraud you catch against how many false alarms.

### ML tools: MLflow, Weights & Biases, DVC — weeks 93–93 (§14)

- [MLflow docs](https://mlflow.org/docs/latest/index.html)
- [Weights & Biases docs](https://docs.wandb.ai/)
- [DVC docs](https://dvc.org/doc)

<a id="week-93"></a>

#### Week 93 · part 1 of 1 · §14

- [2.1 - Experiment tracking intro](https://www.youtube.com/watch?v=MiA7LQin9c8) — DataTalksClub MLOps Zoomcamp · 15 min
- [2.2 - Getting started with MLflow](https://www.youtube.com/watch?v=cESCQE9J3ZE) — DataTalksClub MLOps Zoomcamp · 12 min
- [2.3 - Experiment tracking with MLflow](https://www.youtube.com/watch?v=iaJz-T7VWec) — DataTalksClub MLOps Zoomcamp · 24 min
- [2.4 - Model management](https://www.youtube.com/watch?v=OVUPIX88q88) — DataTalksClub MLOps Zoomcamp · 16 min
- [2.5 - Model registry](https://www.youtube.com/watch?v=TKHU7HAvGH8) — DataTalksClub MLOps Zoomcamp · 35 min
- [2.6 - MLflow in practice](https://www.youtube.com/watch?v=1ykg4YmbFVA) — DataTalksClub MLOps Zoomcamp · 42 min
- [Weights & Biases End-to-End Demo](https://www.youtube.com/watch?v=tHAFujRhZLA) — CoreWeave · 15 min
- [Versioning Data with DVC (Hands-On Tutorial!)](https://www.youtube.com/watch?v=kLKBcPonMYw) — DVCorg · 13 min

*2 h 52 min of video this week (≈ 2 h 18 min at 1.25×)*

- **Do:** Re-run your house-price project with MLflow tracking and the model registry; log the same runs to Weights & Biases; version the dataset with DVC.

<a id="phase-dl"></a>

## Deep learning

*Part 4 · Deep learning · §15, §16, §17 · weeks 94–104 (11 weeks)*

**Deliverable:** Networks you trained yourself in PyTorch: an MLP, a CNN image classifier, an RNN/LSTM, a VAE and a GNN — plus the same model in Keras and JAX and exported to ONNX.

Karpathy’s micrograd shows you backprop from scratch; Andrew Ng explains each training trick; Stanford CS231N covers CNNs. Use Google Colab or Kaggle for a free GPU.

### Neural networks from first principles — weeks 94–96 (§15)

- [MIT 6.S191 labs](https://introtodeeplearning.com/)
- [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html)

<a id="week-94"></a>

#### Week 94 · part 1 of 3 · §15

- [MIT Introduction to Deep Learning \| 6.S191](https://www.youtube.com/watch?v=II4giR4vOOo) — MIT 6.S191 · 56 min
- [But what is a neural network? \| Deep learning chapter 1](https://www.youtube.com/watch?v=aircAruvnKk) — 3Blue1Brown · 19 min
- [Gradient descent, how neural networks learn](https://www.youtube.com/watch?v=IHZwWFHWa-w) — 3Blue1Brown · 21 min
- [Backpropagation, intuitively](https://www.youtube.com/watch?v=Ilg3gGewQ5U) — 3Blue1Brown · 13 min
- [Backpropagation calculus](https://www.youtube.com/watch?v=tIeHLnjs5U8) — 3Blue1Brown · 10 min
- [Neural Network Overview](https://www.youtube.com/watch?v=fXOsFF95ifk) — DeepLearning.AI · Andrew Ng · 4 min
- [Neural Network Representations](https://www.youtube.com/watch?v=CcRkHl75Z-Y) — DeepLearning.AI · Andrew Ng · 5 min
- [Computing Neural Network Output](https://www.youtube.com/watch?v=rMOdrD61IoU) — DeepLearning.AI · Andrew Ng · 10 min

*2 h 18 min of video this week (≈ 1 h 51 min at 1.25×)*

- **Do:** Write out the forward and backward pass of a 2-layer network for one example by hand; do MIT 6.S191 lab 1.

<a id="week-95"></a>

#### Week 95 · part 2 of 3 · §15

- [Vectorizing Across Multiple Examples](https://www.youtube.com/watch?v=xy5MOQpx3aQ) — DeepLearning.AI · Andrew Ng · 9 min
- [Explanation For Vectorized Implementation](https://www.youtube.com/watch?v=kkWRbIb42Ms) — DeepLearning.AI · Andrew Ng · 8 min
- [Activation Functions](https://www.youtube.com/watch?v=Xvg00QnyaIY) — DeepLearning.AI · Andrew Ng · 11 min
- [Why Non-linear Activation Functions](https://www.youtube.com/watch?v=NkOv_k7r6no) — DeepLearning.AI · Andrew Ng · 6 min
- [Derivatives Of Activation Functions](https://www.youtube.com/watch?v=P7_jFxTtJEo) — DeepLearning.AI · Andrew Ng · 8 min
- [Gradient Descent For Neural Networks](https://www.youtube.com/watch?v=7bLEWDZng_M) — DeepLearning.AI · Andrew Ng · 10 min
- [Backpropagation Intuition](https://www.youtube.com/watch?v=yXcQ4B-YSjQ) — DeepLearning.AI · Andrew Ng · 16 min
- [Random Initialization](https://www.youtube.com/watch?v=6by6Xas_Kho) — DeepLearning.AI · Andrew Ng · 8 min
- [Deep L-Layer Neural Network](https://www.youtube.com/watch?v=2gw5tE2ziqA) — DeepLearning.AI · Andrew Ng · 6 min
- [Forward Propagation in a Deep Network](https://www.youtube.com/watch?v=a8i2eJin0lY) — DeepLearning.AI · Andrew Ng · 7 min
- [Getting Matrix Dimensions Right](https://www.youtube.com/watch?v=yslMo3hSbqE) — DeepLearning.AI · Andrew Ng · 11 min
- [Why Deep Representations?](https://www.youtube.com/watch?v=5dWp1mw_XNk) — DeepLearning.AI · Andrew Ng · 11 min
- [Building Blocks of a Deep Neural Network](https://www.youtube.com/watch?v=B7-iPbddhsw) — DeepLearning.AI · Andrew Ng · 9 min
- [Forward and Backward Propagation](https://www.youtube.com/watch?v=qzPQ8cEsVK8) — DeepLearning.AI · Andrew Ng · 10 min
- [Parameters vs Hyperparameters](https://www.youtube.com/watch?v=VTE2KlfoO3Q) — DeepLearning.AI · Andrew Ng · 7 min

*2 h 16 min of video this week (≈ 1 h 49 min at 1.25×)*

- **Do:** Implement a 2-layer network in NumPy (Andrew Ng's planar-data exercise): forward pass, backprop, gradient check.

<a id="week-96"></a>

#### Week 96 · part 3 of 3 · §15

- [The spelled-out intro to neural networks and backpropagation: building micrograd](https://www.youtube.com/watch?v=VMj-3S1tku0) — Andrej Karpathy · 2 h 26 min

*2 h 26 min of video this week (≈ 1 h 57 min at 1.25×)*

- **Do:** Build micrograd alongside Karpathy, then train it on make_moons; add ReLU and a second optimiser.

### PyTorch & training deep networks well — weeks 97–98 (§15, §17)

- [PyTorch tutorials](https://pytorch.org/tutorials/)
- [Dive into Deep Learning (free book)](https://d2l.ai/)

<a id="week-97"></a>

#### Week 97 · part 1 of 2 · §15, §17

- [Introduction to PyTorch](https://www.youtube.com/watch?v=IC0_FRiX-sw) — PyTorch · 24 min
- [Introduction to PyTorch Tensors](https://www.youtube.com/watch?v=r7QDUPb2dCM) — PyTorch · 39 min
- [The Fundamentals of Autograd](https://www.youtube.com/watch?v=M0fX15_-xrY) — PyTorch · 14 min
- [Building Models with PyTorch](https://www.youtube.com/watch?v=OSqIP-mOWOI) — PyTorch · 14 min
- [PyTorch TensorBoard Support](https://www.youtube.com/watch?v=6CEld3hZgqc) — PyTorch · 7 min
- [Training with PyTorch](https://www.youtube.com/watch?v=jF43_wj_DCQ) — PyTorch · 15 min

*1 h 53 min of video this week (≈ 1 h 30 min at 1.25×)*

- **Do:** Rewrite your NumPy network in PyTorch; train an MLP on Fashion-MNIST with a DataLoader and log it to TensorBoard.

<a id="week-98"></a>

#### Week 98 · part 2 of 2 · §15, §17

- [Neural Networks Part 5: ArgMax and SoftMax](https://www.youtube.com/watch?v=KpKog-L9veg) — StatQuest · 14 min
- [Neural Networks Part 6: Cross Entropy](https://www.youtube.com/watch?v=6ArSys5qHAU) — StatQuest · 10 min
- [Dropout Regularization](https://www.youtube.com/watch?v=D8PJAL-MZv8) — DeepLearning.AI · Andrew Ng · 9 min
- [Understanding Dropout](https://www.youtube.com/watch?v=ARq74QuavAo) — DeepLearning.AI · Andrew Ng · 7 min
- [Other Regularization Methods](https://www.youtube.com/watch?v=BOCLq2gpcGU) — DeepLearning.AI · Andrew Ng · 8 min
- [Normalizing Inputs](https://www.youtube.com/watch?v=FDCfw-YqWTE) — DeepLearning.AI · Andrew Ng · 6 min
- [Vanishing/Exploding Gradients](https://www.youtube.com/watch?v=qhXZsFVxGKo) — DeepLearning.AI · Andrew Ng · 6 min
- [Weight Initialization in a Deep Network](https://www.youtube.com/watch?v=s2coXdufOzE) — DeepLearning.AI · Andrew Ng · 6 min
- [Numerical Approximations of Gradients](https://www.youtube.com/watch?v=y1xoI7mBtOc) — DeepLearning.AI · Andrew Ng · 7 min
- [Gradient Checking](https://www.youtube.com/watch?v=QrzApibhohY) — DeepLearning.AI · Andrew Ng · 7 min
- [Gradient Checking Implementation Notes](https://www.youtube.com/watch?v=4Ct3Yujl1dk) — DeepLearning.AI · Andrew Ng · 5 min
- [Normalizing Activations in a Network](https://www.youtube.com/watch?v=tNIpEZLv_eg) — DeepLearning.AI · Andrew Ng · 9 min
- [Fitting Batch Norm Into Neural Networks](https://www.youtube.com/watch?v=em6dfRxYkYU) — DeepLearning.AI · Andrew Ng · 13 min
- [Why Does Batch Norm Work?](https://www.youtube.com/watch?v=nUUqwaxLnWs) — DeepLearning.AI · Andrew Ng · 12 min
- [Batch Norm At Test Time](https://www.youtube.com/watch?v=5qefnAek8OA) — DeepLearning.AI · Andrew Ng · 6 min

*2 h 4 min of video this week (≈ 1 h 39 min at 1.25×)*

- **Do:** Add dropout, weight decay, input normalisation, He initialisation, batch norm and a learning-rate schedule one at a time, and compare the training curves.

### Architectures: CNNs, RNNs, LSTMs, GRUs — weeks 99–102 (§16)

- [CS231n assignments & notes](https://cs231n.github.io/)

<a id="week-99"></a>

#### Week 99 · part 1 of 4 · §16

- [Computer Vision](https://www.youtube.com/watch?v=ArPaAX_PhIs) — DeepLearning.AI · Andrew Ng · 6 min
- [Edge Detection Examples](https://www.youtube.com/watch?v=XuD4C8vJzEQ) — DeepLearning.AI · Andrew Ng · 12 min
- [More Edge Detection](https://www.youtube.com/watch?v=am36dePheDc) — DeepLearning.AI · Andrew Ng · 8 min
- [Padding](https://www.youtube.com/watch?v=smHa2442Ah4) — DeepLearning.AI · Andrew Ng · 10 min
- [Strided Convolutions](https://www.youtube.com/watch?v=tQYZaDn_kSg) — DeepLearning.AI · Andrew Ng · 9 min
- [Convolutions Over Volumes](https://www.youtube.com/watch?v=KTB_OFoAQcc) — DeepLearning.AI · Andrew Ng · 11 min
- [One Layer of a Convolutional Net](https://www.youtube.com/watch?v=jPOAS7uCODQ) — DeepLearning.AI · Andrew Ng · 16 min
- [Simple Convolutional Network Example](https://www.youtube.com/watch?v=3PyJA9AfwSk) — DeepLearning.AI · Andrew Ng · 9 min
- [Pooling Layers](https://www.youtube.com/watch?v=8oOgPUO-TBY) — DeepLearning.AI · Andrew Ng · 10 min
- [CNN Example](https://www.youtube.com/watch?v=bXJx7y51cl0) — DeepLearning.AI · Andrew Ng · 12 min
- [Why Convolutions](https://www.youtube.com/watch?v=ay3zYUeuyhU) — DeepLearning.AI · Andrew Ng · 10 min
- [Resnets](https://www.youtube.com/watch?v=ZILIbUvp5lk) — DeepLearning.AI · Andrew Ng · 7 min
- [Why ResNets Work](https://www.youtube.com/watch?v=RYth6EbBUqM) — DeepLearning.AI · Andrew Ng · 9 min

*2 h 8 min of video this week (≈ 1 h 42 min at 1.25×)*

- **Do:** Implement a 2-D convolution in NumPy and check it against torch.nn.functional.conv2d; add a residual connection to a small CNN and train it on CIFAR-10.

<a id="week-100"></a>

#### Week 100 · part 2 of 4 · §16

- [Lecture 5: Image Classification with CNNs](https://www.youtube.com/watch?v=f3g1zGdxptI) — Stanford CS231N · 1 h 8 min
- [Lecture 6: CNN Architectures](https://www.youtube.com/watch?v=aVJy4O5TOk8) — Stanford CS231N · 1 h 11 min

*2 h 19 min of video this week (≈ 1 h 51 min at 1.25×)*

- **Do:** Do the CNN part of CS231n assignment 2; load a pretrained ResNet from torchvision and inspect its layers.

<a id="week-101"></a>

#### Week 101 · part 3 of 4 · §16

- [Transfer Learning](https://www.youtube.com/watch?v=FQM13HkEfBk) — DeepLearning.AI · Andrew Ng · 9 min
- [Data Augmentation](https://www.youtube.com/watch?v=JI8saFjK84o) — DeepLearning.AI · Andrew Ng · 10 min
- [Recurrent Neural Networks (RNNs)](https://www.youtube.com/watch?v=AsNTP8Kwu80) — StatQuest · 17 min
- [Long Short-Term Memory (LSTM)](https://www.youtube.com/watch?v=YCzL96nL7j0) — StatQuest · 21 min
- [Gated Recurrent Unit (GRU) Equations Explained](https://www.youtube.com/watch?v=hkJNjxlEO-s) — DataMListic · 9 min
- [Lecture 7: Recurrent Neural Networks](https://www.youtube.com/watch?v=kG2lAPBF7zA) — Stanford CS231N · 1 h 12 min

*2 h 17 min of video this week (≈ 1 h 49 min at 1.25×)*

- **Do:** Fine-tune a pretrained ResNet on a small image dataset with data augmentation; train a character-level LSTM and a GRU on a text file.

<a id="week-102"></a>

#### Week 102 · part 4 of 4 · §16 · project week

No new videos: the whole week goes to the project.

- **Do:** Project — CNN image classifier: fine-tune a pretrained ResNet or EfficientNet on a dataset you choose (for example a Food-101 subset) with augmentation; show learning curves and a confusion matrix, and publish a Gradio demo on Hugging Face Spaces.

### Autoencoders, VAEs, GANs & graph neural networks — weeks 103–103 (§16)

- [PyTorch Geometric](https://pytorch-geometric.readthedocs.io/)

<a id="week-103"></a>

#### Week 103 · part 1 of 1 · §16

- [Autoencoders \| Deep Learning Animated](https://www.youtube.com/watch?v=hZ4a4NgM3u0) — Deepia · 12 min
- [Variational Autoencoders](https://www.youtube.com/watch?v=9zKuYvjFFS8) — Arxiv Insights · 15 min
- [A Friendly Introduction to Generative Adversarial Networks (GANs)](https://www.youtube.com/watch?v=8L11aMN5KY8) — Luis Serrano Academy · 21 min
- [Lecture 6.1 - Introduction to Graph Neural Networks](https://www.youtube.com/watch?v=F3PgltDzllc) — Stanford CS224W · 11 min
- [Lecture 6.3 - Deep Learning for Graphs](https://www.youtube.com/watch?v=MH4yvtgAR-4) — Stanford CS224W · 36 min
- [Lecture 7.2 - A Single Layer of a GNN](https://www.youtube.com/watch?v=247Mkqj_wRM) — Stanford CS224W · 40 min
- [Lecture 7.3 - Stacking layers of a GNN](https://www.youtube.com/watch?v=ew1cnUjRgl4) — Stanford CS224W · 18 min

*2 h 32 min of video this week (≈ 2 h 2 min at 1.25×)*

- **Do:** Train an autoencoder and a VAE on MNIST and plot the latent space; train a small GAN; train a GCN on the Cora dataset with PyTorch Geometric.

### TensorFlow/Keras, JAX & ONNX — weeks 104–104 (§17)

- [Keras getting started](https://keras.io/getting_started/)
- [JAX docs](https://jax.readthedocs.io/)
- [ONNX Runtime docs](https://onnxruntime.ai/docs/)

<a id="week-104"></a>

#### Week 104 · part 1 of 1 · §17

- [François Chollet - Creating Keras 3](https://www.youtube.com/watch?v=JDaMpwCiiJU) — Google for Developers · 1 h 6 min
- [Machine Learning with JAX - From Zero to Hero \| Tutorial #1](https://www.youtube.com/watch?v=SstuvS-tVc0) — Aleksa Gordić - The AI Epiphany · 1 h 18 min
- [PyTorch ONNX Export Support - Lara Haidar, Microsoft](https://www.youtube.com/watch?v=IDc3SzRbkxM) — PyTorch Foundation · 5 min
- [Introduction to ONNX Runtime](https://www.youtube.com/watch?v=Wp5PaRpudlk) — NVIDIA Developer · 8 min

*2 h 36 min of video this week (≈ 2 h 5 min at 1.25×)*

- **Do:** Rebuild your Fashion-MNIST MLP in Keras 3 and in JAX (jax.grad with optax); export the PyTorch model to ONNX, run it with onnxruntime and compare outputs and speed.

<a id="phase-rl"></a>

## Reinforcement learning

*Part 3 · Classical ML · §13 · weeks 105–112 (8 weeks)*

**Deliverable:** An RL agent you built: tabular Q-learning, then DQN and PPO on Gymnasium environments, with learning curves.

Placed after deep learning so DQN, policy gradients and PPO make sense. David Silver’s DeepMind course is the classic; Pieter Abbeel adds the deep-RL algorithms.

### Reinforcement learning (David Silver, Pieter Abbeel) — weeks 105–112 (§13)

- [Sutton & Barto (free book)](http://incompleteideas.net/book/the-book-2nd.html)
- [Spinning Up in Deep RL](https://spinningup.openai.com/)
- [Gymnasium](https://gymnasium.farama.org/)
- [CleanRL single-file implementations](https://docs.cleanrl.dev/)

<a id="week-105"></a>

#### Week 105 · part 1 of 8 · §13

- [Lecture 1: Introduction to Reinforcement Learning](https://www.youtube.com/watch?v=2pWv7GOvuf0) — DeepMind · David Silver · 1 h 28 min
- [Lecture 2: Markov Decision Process](https://www.youtube.com/watch?v=lfHX2hHRMVQ) — DeepMind · David Silver · 1 h 8 min · watch 0:00 → 1:08:00

*2 h 36 min of video this week (≈ 2 h 5 min at 1.25×)*

- **Do:** Describe the agent, environment, states, actions, rewards and policy for 3 everyday tasks; compute discounted returns for a short reward sequence.

<a id="week-106"></a>

#### Week 106 · part 2 of 8 · §13

- [Lecture 2: Markov Decision Process](https://www.youtube.com/watch?v=lfHX2hHRMVQ&t=4080s) — DeepMind · David Silver · 34 min · watch 1:08:00 → 1:42:05
- [Lecture 3: Planning by Dynamic Programming](https://www.youtube.com/watch?v=Nd1-UUMVfz4) — DeepMind · David Silver · 1 h 39 min

*2 h 13 min of video this week (≈ 1 h 47 min at 1.25×)*

- **Do:** Write the Bellman equations for a small MDP; implement policy evaluation, policy iteration and value iteration on Gymnasium FrozenLake.

<a id="week-107"></a>

#### Week 107 · part 3 of 8 · §13

- [Lecture 4: Model-Free Prediction](https://www.youtube.com/watch?v=PnHCvfgC_ZA) — DeepMind · David Silver · 1 h 37 min
- [Lecture 5: Model Free Control](https://www.youtube.com/watch?v=0g4j2k_Ggc4) — DeepMind · David Silver · 1 h 4 min · watch 0:00 → 1:04:00

*2 h 41 min of video this week (≈ 2 h 9 min at 1.25×)*

- **Do:** Implement Monte Carlo and TD(0) prediction, then SARSA on CliffWalking.

<a id="week-108"></a>

#### Week 108 · part 4 of 8 · §13

- [Lecture 5: Model Free Control](https://www.youtube.com/watch?v=0g4j2k_Ggc4&t=3840s) — DeepMind · David Silver · 33 min · watch 1:04:00 → 1:36:31
- [Lecture 6: Value Function Approximation](https://www.youtube.com/watch?v=UoPei5o4fps) — DeepMind · David Silver · 1 h 37 min
- [Lecture 7: Policy Gradient Methods](https://www.youtube.com/watch?v=KHZVXao4qXs) — DeepMind · David Silver · 31 min · watch 0:00 → 31:00

*2 h 40 min of video this week (≈ 2 h 8 min at 1.25×)*

- **Do:** Implement tabular Q-learning on Taxi-v3, then Q-learning with a linear value-function approximator on CartPole.

<a id="week-109"></a>

#### Week 109 · part 5 of 8 · §13

- [Lecture 7: Policy Gradient Methods](https://www.youtube.com/watch?v=KHZVXao4qXs&t=1860s) — DeepMind · David Silver · 1 h 3 min · watch 31:00 → 1:33:58
- [L2 Deep Q-Learning](https://www.youtube.com/watch?v=Psrhxy88zww) — Pieter Abbeel · 34 min
- [L3 Policy Gradients and Advantage Estimation](https://www.youtube.com/watch?v=AKbX1Zvo7r8) — Pieter Abbeel · 41 min

*2 h 18 min of video this week (≈ 1 h 51 min at 1.25×)*

- **Do:** Implement REINFORCE on CartPole in PyTorch, then DQN with a replay buffer and a target network.

<a id="week-110"></a>

#### Week 110 · part 6 of 8 · §13

- [L4 TRPO and PPO](https://www.youtube.com/watch?v=KjWF8VIMGiY) — Pieter Abbeel · 25 min
- [L5 DDPG and SAC](https://www.youtube.com/watch?v=pg-lKy7JIRk) — Pieter Abbeel · 12 min
- [L6 Model-based RL](https://www.youtube.com/watch?v=2o1yrkbpcUk) — Pieter Abbeel · 18 min
- [Introduction to OpenAI Gym (Gymnasium): Cart-Pole Environment - Reinforcement Learning Tutorial](https://www.youtube.com/watch?v=2sp_eucoX2I) — Aleksandar Haber PhD · 21 min
- [Introduction to Multi-Agent Reinforcement Learning](https://www.youtube.com/watch?v=qgb0gyrpiGk) — MATLAB · 15 min
- [Multi-Agent AI by Noam Brown](https://www.youtube.com/watch?v=SrLcGdVOb9w) — UC Berkeley Agentic AI MOOC · 55 min

*2 h 26 min of video this week (≈ 1 h 57 min at 1.25×)*

- **Do:** Train PPO (actor-critic) and SAC with Stable-Baselines3 on LunarLander and Pendulum and compare learning curves; read the Spinning Up ‘Key concepts’ page.

<a id="week-111"></a>

#### Week 111 · part 7 of 8 · §13 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 5 — RL agent (week 1 of 2): implement DQN from scratch for Gymnasium LunarLander; log returns and tune the replay buffer, ε-schedule and target-network updates.

<a id="week-112"></a>

#### Week 112 · part 8 of 8 · §13 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 5 — RL agent (week 2 of 2): implement PPO from scratch (use CleanRL's single-file PPO as a reference) on the same environment; compare it with your DQN and with Stable-Baselines3; record a video of the trained agent.

<a id="phase-nlp"></a>

## Natural language processing

*Part 5 · LLMs · §18 · weeks 113–118 (6 weeks)*

**Deliverable:** Classic NLP pipelines (tokenise, TF-IDF, NER) and neural language models (word2vec, makemore, a seq2seq translator); the fine-tuned sentiment classifier follows in the first Transformer weeks.

codebasics for practical classic NLP, Stanford CS224N for the theory, Karpathy’s makemore for building language models by hand.

### From text processing to neural language models — weeks 113–118 (§18)

- [CS224N course site (assignments)](https://web.stanford.edu/class/cs224n/)
- [Jurafsky & Martin, Speech and Language Processing (free)](https://web.stanford.edu/~jurafsky/slp3/)
- [spaCy free course](https://course.spacy.io/)

<a id="week-113"></a>

#### Week 113 · part 1 of 6 · §18

- [NLP Pipeline](https://www.youtube.com/watch?v=S3EId9uatxI) — codebasics · 26 min
- [Tokenization in Spacy](https://www.youtube.com/watch?v=_lR3RjvYvF4) — codebasics · 36 min
- [Stemming and Lemmatization](https://www.youtube.com/watch?v=HHAilAC3cXw) — codebasics · 17 min
- [Named Entity Recognition (NER)](https://www.youtube.com/watch?v=2XUhKpH0p4M) — codebasics · 23 min
- [Text Representation Using Bag Of Words (BOW)](https://www.youtube.com/watch?v=Yt1Sw6yWjlw) — codebasics · 34 min

*2 h 15 min of video this week (≈ 1 h 48 min at 1.25×)*

- **Do:** With spaCy, tokenise, lemmatise and extract named entities from 20 news articles; build a bag-of-words text classifier.

<a id="week-114"></a>

#### Week 114 · part 2 of 6 · §18

- [Text Representation Using TF-IDF](https://www.youtube.com/watch?v=ATK6fm3cYfI) — codebasics · 36 min
- [Relation Extraction \| Stanford CS224U Natural Language Understanding \| Spring 2021](https://www.youtube.com/watch?v=4AjieiJ1CXo) — Stanford Online · 13 min
- [Lecture 1 - Intro and Word Vectors](https://www.youtube.com/watch?v=DzpHeXVSC5I) — Stanford CS224N · 1 h 20 min

*2 h 10 min of video this week (≈ 1 h 44 min at 1.25×)*

- **Do:** Classify news headlines with TF-IDF and logistic regression; write a rule-based relation extractor (‘X founded Y’) with spaCy's Matcher.

<a id="week-115"></a>

#### Week 115 · part 3 of 6 · §18

- [Lecture 2 - Word Vectors and Language Models](https://www.youtube.com/watch?v=nBor4jfWetQ) — Stanford CS224N · 1 h 19 min
- [Word Embedding and Word2Vec](https://www.youtube.com/watch?v=viZrOnJclY0) — StatQuest · 16 min
- [Word2Vec, GloVe, FastText- EXPLAINED!](https://www.youtube.com/watch?v=9S0-OC4LFNo) — CodeEmporium · 13 min
- [fastText Tutorial \| Train Custom Word Vectors in fastText](https://www.youtube.com/watch?v=Br-Ozg9D4mc) — codebasics · 36 min

*2 h 25 min of video this week (≈ 1 h 56 min at 1.25×)*

- **Do:** Train word2vec with gensim on a corpus and explore analogies and nearest neighbours; train a fastText classifier.

<a id="week-116"></a>

#### Week 116 · part 4 of 6 · §18

- [The spelled-out intro to language modeling: building makemore](https://www.youtube.com/watch?v=PaCmpygFfXo) — Andrej Karpathy · 1 h 58 min
- [Building makemore Part 2: MLP](https://www.youtube.com/watch?v=TCH_1BHY58I) — Andrej Karpathy · 38 min · watch 0:00 → 38:00

*2 h 36 min of video this week (≈ 2 h 5 min at 1.25×)*

- **Do:** Build the bigram and MLP language models with Karpathy and generate new names.

<a id="week-117"></a>

#### Week 117 · part 5 of 6 · §18

- [Building makemore Part 2: MLP](https://www.youtube.com/watch?v=TCH_1BHY58I&t=2280s) — Andrej Karpathy · 38 min · watch 38:00 → 1:15:40
- [Building makemore Part 3: Activations & Gradients, BatchNorm](https://www.youtube.com/watch?v=P6sfmUTpUmc) — Andrej Karpathy · 1 h 56 min

*2 h 34 min of video this week (≈ 2 h 3 min at 1.25×)*

- **Do:** Finish makemore part 2, then do part 3: plot activation and gradient statistics and add batch norm.

<a id="week-118"></a>

#### Week 118 · part 6 of 6 · §18

- [Lecture 5 - Recurrent Neural Networks](https://www.youtube.com/watch?v=fyc0Jzr74y4) — Stanford CS224N · 1 h 19 min
- [Lecture 6 - Sequence to Sequence Models](https://www.youtube.com/watch?v=Ba6Fn1-Jsfw) — Stanford CS224N · 1 h 17 min

*2 h 36 min of video this week (≈ 2 h 5 min at 1.25×)*

- **Do:** Do CS224N assignment 3 or 4; build a seq2seq translator with attention (the PyTorch ‘NLP from scratch’ tutorial).

<a id="phase-llm"></a>

## Transformers & large language models

*Part 5 · LLMs · §19–§23 · weeks 119–144 (26 weeks)*

**Deliverable:** A GPT you trained from scratch with your own tokenizer, a LoRA/QLoRA fine-tune aligned with DPO, and a quantised model served fast — and you can explain Llama, Qwen, Gemma and Mistral.

This is the heart of the plan. Karpathy (build it), Stanford CS336 (how real labs do it), Umar Jamil (paper-level detail).

### The Transformer architecture — weeks 119–122 (§19 (+ §18))

- [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)
- [nanoGPT](https://github.com/karpathy/nanoGPT)
- [Hugging Face LLM course](https://huggingface.co/learn/llm-course)

<a id="week-119"></a>

#### Week 119 · part 1 of 4 · §19 (+ §18)

- [Large Language Models explained briefly](https://www.youtube.com/watch?v=LPZh9BOjkQs) — 3Blue1Brown · 8 min
- [Transformers, the tech behind LLMs](https://www.youtube.com/watch?v=wjZofJX0v4M) — 3Blue1Brown · 27 min
- [Attention in transformers, step-by-step](https://www.youtube.com/watch?v=eMlx5fFNoYc) — 3Blue1Brown · 26 min
- [Attention for Neural Networks](https://www.youtube.com/watch?v=PSs6nxngL6k) — StatQuest · 16 min
- [Transformer Neural Networks, ChatGPT's foundation](https://www.youtube.com/watch?v=zxQyTK8quyY) — StatQuest · 36 min
- [Lecture 8 - Self-Attention and Transformers](https://www.youtube.com/watch?v=LWMzyfvuehA) — Stanford CS224N · 39 min · watch 0:00 → 39:00

*2 h 32 min of video this week (≈ 2 h 2 min at 1.25×)*

- **Do:** Draw a transformer block from memory (embeddings, attention, MLP, residuals, layer norm); compute scaled dot-product attention for 3 tokens by hand and in NumPy.

<a id="week-120"></a>

#### Week 120 · part 2 of 4 · §19 (+ §18)

- [Lecture 8 - Self-Attention and Transformers](https://www.youtube.com/watch?v=LWMzyfvuehA&t=2340s) — Stanford CS224N · 38 min · watch 39:00 → 1:17:04
- [Attention is all you need (Transformer) - Model explanation (including math), Inference and Training](https://www.youtube.com/watch?v=bCz4OMemCcA) — Umar Jamil · 58 min
- [Positional embeddings in transformers EXPLAINED \| Demystifying positional encodings.](https://www.youtube.com/watch?v=1biZfFLPRSY) — AI Coffee Break with Letitia · 10 min
- [Rotary Positional Embeddings: Combining Absolute and Relative](https://www.youtube.com/watch?v=o29P0Kpobz0) — Efficient NLP · 11 min
- [Layer Normalization - EXPLAINED (in Transformer Neural Networks)](https://www.youtube.com/watch?v=G45TuC6zRf4) — CodeEmporium · 14 min
- [How might LLMs store facts](https://www.youtube.com/watch?v=9-Jl0dxWQs8) — 3Blue1Brown · 23 min

*2 h 33 min of video this week (≈ 2 h 3 min at 1.25×)*

- **Do:** Implement multi-head attention with a causal mask, sinusoidal positional encodings and RoPE in PyTorch; print the tensor shapes at every step.

<a id="week-121"></a>

#### Week 121 · part 3 of 4 · §19 (+ §18)

- [Let's build GPT: from scratch, in code, spelled out.](https://www.youtube.com/watch?v=kCc8FmEb1nY) — Andrej Karpathy · 1 h 56 min
- [Decoder-Only Transformers, ChatGPTs specific Transformer](https://www.youtube.com/watch?v=bQ5BoolX9Ag) — StatQuest · 37 min

*2 h 33 min of video this week (≈ 2 h 2 min at 1.25×)*

- **Do:** Build nanoGPT on Tiny Shakespeare alongside Karpathy; train it on Colab and sample from it with different context windows.

<a id="week-122"></a>

#### Week 122 · part 4 of 4 · §19 (+ §18)

- [Encoder-Only Transformers (like BERT) for RAG](https://www.youtube.com/watch?v=GDN649X_acE) — StatQuest · 19 min
- [BERT explained: Training, Inference, BERT vs GPT/LLamA, Fine tuning, \[CLS\] token](https://www.youtube.com/watch?v=90mGPxR2GgY) — Umar Jamil · 55 min
- [HuggingFace Crash Course - Sentiment Analysis, Model Hub, Fine Tuning](https://www.youtube.com/watch?v=GSt00_-0ncQ) — Patrick Loeber · 38 min
- [Danqi Chen: From Reading Comprehension to Open-Domain Question Answering](https://www.youtube.com/watch?v=1RN88O9C13U) — Ai2 · 53 min

*2 h 45 min of video this week (≈ 2 h 12 min at 1.25×)*

- **Do:** Fine-tune a BERT model for sentiment analysis with the Hugging Face Trainer on IMDB and compare it with your TF-IDF baseline; run an extractive question-answering pipeline.

### LLM architecture, tokenisers, pretraining, data, scaling & evaluation — weeks 123–131 (§20)

- [Stanford CS336 assignments](https://stanford-cs336.github.io/)
- [minbpe](https://github.com/karpathy/minbpe)
- [build-nanogpt](https://github.com/karpathy/build-nanogpt)
- [FineWeb write-up](https://huggingface.co/spaces/HuggingFaceFW/blogpost-fineweb-v1)
- [lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness)

<a id="week-123"></a>

#### Week 123 · part 1 of 9 · §20

- [Deep dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) — Andrej Karpathy · 2 h 49 min · watch 0:00 → 2:49:00

*2 h 49 min of video this week (≈ 2 h 15 min at 1.25×)*

- **Do:** Write a one-page summary of how an LLM is made: data → tokens → pretraining → post-training → inference.

<a id="week-124"></a>

#### Week 124 · part 2 of 9 · §20

- [Deep dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI&t=10140s) — Andrej Karpathy · 42 min · watch 2:49:00 → 3:31:24
- [Let's build the GPT Tokenizer](https://www.youtube.com/watch?v=zduSFxRajkE) — Andrej Karpathy · 2 h 14 min

*2 h 56 min of video this week (≈ 2 h 21 min at 1.25×)*

- **Do:** Build the BPE tokenizer with Karpathy (minbpe); train it on your own text and compare with tiktoken and a SentencePiece model.

<a id="week-125"></a>

#### Week 125 · part 3 of 9 · §20

- [Lecture 1: Overview and Tokenization](https://www.youtube.com/watch?v=SQ3fZ1sAqXI) — Stanford CS336 · 1 h 19 min
- [Lec. 2: Pytorch, Resource Accounting](https://www.youtube.com/watch?v=msHyYioAyNE) — Stanford CS336 · 1 h 19 min

*2 h 38 min of video this week (≈ 2 h 7 min at 1.25×)*

- **Do:** Start CS336 assignment 1: the BPE tokenizer. Count the FLOPs and memory of a small transformer by hand.

<a id="week-126"></a>

#### Week 126 · part 4 of 9 · §20

- [Lec. 3: Architectures, Hyperparameters](https://www.youtube.com/watch?v=ptFiH_bHnJw) — Stanford CS336 · 1 h 27 min
- [Lecture 9 - Pretraining](https://www.youtube.com/watch?v=DGfCRXuNA2w) — Stanford CS224N · 1 h 19 min

*2 h 46 min of video this week (≈ 2 h 13 min at 1.25×)*

- **Do:** Continue CS336 assignment 1: implement RMSNorm, SwiGLU, RoPE and the transformer LM. Compare causal (GPT) and masked (BERT) language-model objectives in a paragraph.

<a id="week-127"></a>

#### Week 127 · part 5 of 9 · §20

- [Lecture 9: Scaling laws 1](https://www.youtube.com/watch?v=6Q-ESEmDf4Q) — Stanford CS336 · 1 h 5 min
- [Lecture 13: Data 1](https://www.youtube.com/watch?v=WePxmeXU1xg) — Stanford CS336 · 1 h 19 min

*2 h 24 min of video this week (≈ 1 h 56 min at 1.25×)*

- **Do:** Fit a scaling law to the final loss of 3–4 small model sizes you train; filter and deduplicate a small web-text sample with MinHash.

<a id="week-128"></a>

#### Week 128 · part 6 of 9 · §20

- [How to Create an LLM Dataset \| FineWeb Overview](https://www.youtube.com/watch?v=vB9pHTZKoGQ) — Hugging Face and Alejandro AO · 29 min
- [Let's reproduce GPT-2 (124M)](https://www.youtube.com/watch?v=l8pRSuU81PU) — Andrej Karpathy · 2 h 1 min · watch 0:00 → 2:01:00

*2 h 30 min of video this week (≈ 2 h at 1.25×)*

- **Do:** Start reproducing GPT-2 (124M) with Karpathy (build-nanogpt).

<a id="week-129"></a>

#### Week 129 · part 7 of 9 · §20

- [Let's reproduce GPT-2 (124M)](https://www.youtube.com/watch?v=l8pRSuU81PU&t=7260s) — Andrej Karpathy · 2 h · watch 2:01:00 → 4:01:26

*2 h of video this week (≈ 1 h 36 min at 1.25×)*

- **Do:** Finish the GPT-2 reproduction with mixed precision, torch.compile and flash attention; train on a FineWeb-Edu shard and save checkpoints.

<a id="week-130"></a>

#### Week 130 · part 8 of 9 · §20

- [Lecture 12: Evaluation](https://www.youtube.com/watch?v=x-R5l2HsXqM) — Stanford CS336 · 1 h 21 min
- [Mamba and S4 Explained: Architecture, Parallel Scan, Kernel Fusion, Recurrent, Convolution, Math](https://www.youtube.com/watch?v=8Q_tqwpTpVU) — Umar Jamil · 1 h 14 min

*2 h 35 min of video this week (≈ 2 h 4 min at 1.25×)*

- **Do:** Evaluate your model with lm-evaluation-harness (HellaSwag) and held-out perplexity; check a benchmark for contamination with n-gram overlap; write one paragraph on how state-space models differ from attention.

<a id="week-131"></a>

#### Week 131 · part 9 of 9 · §20 · project week

No new videos: the whole week goes to the project.

- **Do:** Project — your own GPT: train a 10–50M-parameter GPT with your own BPE tokenizer on a corpus you choose; report loss curves, samples and HellaSwag or perplexity; publish the code and a model card on Hugging Face.

### Fine-tuning & alignment: SFT, PEFT, LoRA/QLoRA, RLHF, DPO, GRPO — weeks 132–137 (§21)

- [TRL docs](https://huggingface.co/docs/trl)
- [PEFT docs](https://huggingface.co/docs/peft)
- [Unsloth (fast QLoRA on free GPUs)](https://docs.unsloth.ai/)

<a id="week-132"></a>

#### Week 132 · part 1 of 6 · §21

- [Lecture 10 - Post-training by Archit Sharma](https://www.youtube.com/watch?v=35X6zlhoCy4) — Stanford CS224N · 1 h 20 min
- [Lecture 6: Instruction Tuning](https://www.youtube.com/watch?v=iWcGS0gCL1E) — CMU Advanced NLP · Graham Neubig · 1 h 6 min

*2 h 26 min of video this week (≈ 1 h 57 min at 1.25×)*

- **Do:** Run full supervised fine-tuning of a small model (for example SmolLM2 or Qwen3-0.6B) on an instruction dataset with TRL's SFTTrainer.

<a id="week-133"></a>

#### Week 133 · part 2 of 6 · §21

- [LLM (Parameter Efficient) Fine Tuning - Explained!](https://www.youtube.com/watch?v=HcVtpLAGMXo) — CodeEmporium · 23 min
- [What is Prompt Tuning?](https://www.youtube.com/watch?v=yu27PWzJI_Y) — IBM Technology · 9 min
- [LoRA: Low-Rank Adaptation of Large Language Models - Explained visually + PyTorch code from scratch](https://www.youtube.com/watch?v=PXWYUTMt-AU) — Umar Jamil · 27 min
- [QLoRA: Efficient Finetuning of Quantized LLMs \| Tim Dettmers](https://www.youtube.com/watch?v=fQirE9N5q_Y) — AMLD Intelligence Summit · 31 min
- [Reinforcement Learning with Human Feedback (RLHF)](https://www.youtube.com/watch?v=qPN_XZcJf_s) — StatQuest · 18 min
- [Lecture 15: Alignment - SFT/RLHF](https://www.youtube.com/watch?v=Dfu7vC9jo4w) — Stanford CS336 · 37 min · watch 0:00 → 37:00

*2 h 24 min of video this week (≈ 1 h 56 min at 1.25×)*

- **Do:** Implement a LoRA layer from scratch on one linear layer; then fine-tune with Hugging Face PEFT using LoRA and QLoRA (4-bit) and compare GPU memory; try prompt tuning.

<a id="week-134"></a>

#### Week 134 · part 3 of 6 · §21

- [Lecture 15: Alignment - SFT/RLHF](https://www.youtube.com/watch?v=Dfu7vC9jo4w&t=2220s) — Stanford CS336 · 38 min · watch 37:00 → 1:14:51
- [Direct Preference Optimization (DPO) explained: Bradley-Terry model, log probabilities, math](https://www.youtube.com/watch?v=hvGa5Mba4c8) — Umar Jamil · 49 min
- [Lecture 16: Alignment - RL 1](https://www.youtube.com/watch?v=46f2QTDB08Q) — Stanford CS336 · 40 min · watch 0:00 → 40:00

*2 h 7 min of video this week (≈ 1 h 41 min at 1.25×)*

- **Do:** Derive the DPO loss from the RLHF objective on paper; train with TRL's DPOTrainer on a preference dataset.

<a id="week-135"></a>

#### Week 135 · part 4 of 6 · §21

- [Lecture 16: Alignment - RL 1](https://www.youtube.com/watch?v=46f2QTDB08Q&t=2400s) — Stanford CS336 · 41 min · watch 40:00 → 1:20:32
- [DeepSeek's GRPO (Group Relative Policy Optimization) \| Reinforcement Learning for LLMs](https://www.youtube.com/watch?v=xT4jxQUl0X8) — Julia Turc · 23 min
- [RLAIF vs. RLHF: the technology behind Anthropic’s Claude (Constitutional AI Explained)](https://www.youtube.com/watch?v=nNHBb_2hMWI) — AssemblyAI · 6 min
- [Lecture 15 - After DPO by Nathan Lambert](https://www.youtube.com/watch?v=dnF463_Ar9I) — Stanford CS224N · 1 h 9 min
- [AI Eval Concepts Explained in 15 Minutes](https://www.youtube.com/watch?v=3rlYBCDK0K4) — Hamel Husain · 14 min
- [What is domain adaptation?](https://www.youtube.com/watch?v=0Oxphw4Q9fo) — NA · 2 min

*2 h 35 min of video this week (≈ 2 h 4 min at 1.25×)*

- **Do:** Train a small model with GRPO on GSM8K using TRL; build a 50-prompt eval set and score the base and tuned models with an LLM judge.

<a id="week-136"></a>

#### Week 136 · part 5 of 6 · §21 · project week

No new videos: the whole week goes to the project.

- **Do:** Project — fine-tune & align (week 1 of 2): pick a domain (your notes, a support FAQ, a subject you know), build an SFT dataset and fine-tune a 1–8B open model with QLoRA on Colab or Kaggle.

<a id="week-137"></a>

#### Week 137 · part 6 of 6 · §21 · project week

No new videos: the whole week goes to the project.

- **Do:** Project — fine-tune & align (week 2 of 2): collect preference pairs and run DPO; evaluate base vs SFT vs DPO on your eval set; merge the adapter and publish the model with a model card.

### Inference & optimisation: quantisation, KV cache, FlashAttention, batching, MoE — weeks 138–141 (§22)

- [vLLM docs](https://docs.vllm.ai/)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [MIT 6.5940 EfficientML (slides & labs)](https://efficientml.ai/)

<a id="week-138"></a>

#### Week 138 · part 1 of 4 · §22

- [Number Formats: From FP32 to FP4 \| LLM Systems, Explained #9](https://www.youtube.com/watch?v=pAJHTxBxK4Y) — Open Study · 19 min
- [Quantization explained with PyTorch - Post-Training Quantization, Quantization-Aware Training](https://www.youtube.com/watch?v=0VdNflU08yA) — Umar Jamil · 51 min
- [Lecture 5 - Quantization (Part I)](https://www.youtube.com/watch?v=Qg_3N8pdK9s) — MIT 6.5940 EfficientML · 1 h 8 min
- [Lecture 6 - Quantization (Part II)](https://www.youtube.com/watch?v=_sHTMuOQY5A) — MIT 6.5940 EfficientML · 31 min · watch 0:00 → 31:00

*2 h 49 min of video this week (≈ 2 h 15 min at 1.25×)*

- **Do:** Quantise a weight matrix to INT8 with absmax and zero-point schemes in PyTorch and measure the error; load a model in FP16, BF16, 8-bit and 4-bit and compare memory and output quality.

<a id="week-139"></a>

#### Week 139 · part 2 of 4 · §22

- [Lecture 6 - Quantization (Part II)](https://www.youtube.com/watch?v=_sHTMuOQY5A&t=1860s) — MIT 6.5940 EfficientML · 31 min · watch 31:00 → 1:01:48
- [The KV Cache: Memory Usage in Transformers](https://www.youtube.com/watch?v=80bIUggRJf4) — Efficient NLP · 9 min
- [Multi-Head Attention (MHA), Multi-Query Attention (MQA), Grouped Query Attention (GQA) Explained](https://www.youtube.com/watch?v=o68RRGxAtDo) — DataMListic · 7 min
- [FlashAttention — Tri Dao](https://www.youtube.com/watch?v=gMOAud7hZg4) — Stanford MLSys Seminars · 59 min
- [vLLM and PagedAttention — fast LLM serving](https://www.youtube.com/watch?v=5ZlavKF_98U) — Anyscale · 32 min
- [Gentle Introduction to Static, Dynamic, and Continuous Batching for LLM Inference](https://www.youtube.com/watch?v=yjvMtJNecec) — neuralkian · 8 min
- [Speculative Decoding: When Two LLMs are Faster than One](https://www.youtube.com/watch?v=S-8yr_RibJ4) — Efficient NLP · 13 min

*2 h 38 min of video this week (≈ 2 h 7 min at 1.25×)*

- **Do:** Add a KV cache to your nanoGPT and measure tokens per second with and without it; implement top-k and top-p sampling and speculative decoding with a small draft model.

<a id="week-140"></a>

#### Week 140 · part 3 of 4 · §22

- [Lecture 10: Inference](https://www.youtube.com/watch?v=fcgPYo3OtV0) — Stanford CS336 · 1 h 23 min
- [Lecture 13 - LLM Deployment Techniques](https://www.youtube.com/watch?v=8TbTEyeQd8I) — MIT 6.5940 EfficientML · 1 h 9 min

*2 h 32 min of video this week (≈ 2 h 2 min at 1.25×)*

- **Do:** Serve a model with vLLM and with llama.cpp (GGUF); benchmark latency and throughput at several batch sizes and context lengths.

<a id="week-141"></a>

#### Week 141 · part 4 of 4 · §22

- [Mastering LLM Inference Optimization From Theory to Cost Effective Deployment: Mark Moyou](https://www.youtube.com/watch?v=9tvJ_GYJA-o) — AI Engineer · 34 min
- [A Visual Guide to Mixture of Experts (MoE) in LLMs](https://www.youtube.com/watch?v=sOPDGQjFcuM) — Maarten Grootendorst · 20 min
- [Lecture 4: Mixture of experts](https://www.youtube.com/watch?v=LPv1KfUXLCo) — Stanford CS336 · 1 h 22 min

*2 h 15 min of video this week (≈ 1 h 48 min at 1.25×)*

- **Do:** Implement a top-2 mixture-of-experts layer with a load-balancing loss; quantise a model with AWQ or GPTQ and compare quality.

### Modern model families: Llama, Qwen, Gemma, Mistral, DeepSeek, reasoning & small models — weeks 142–144 (§23)

- [Llama 3 paper](https://arxiv.org/abs/2407.21783)
- [Qwen3 technical report](https://arxiv.org/abs/2505.09388)
- [Gemma 3 technical report](https://arxiv.org/abs/2503.19786)
- [Mixtral paper](https://arxiv.org/abs/2401.04088)
- [DeepSeek-R1 paper](https://arxiv.org/abs/2501.12948)
- [Ollama](https://ollama.com/)

<a id="week-142"></a>

#### Week 142 · part 1 of 3 · §23

- [Lecture 2 - Transformer-Based Models & Tricks](https://www.youtube.com/watch?v=yT84Y5zCnaA) — Stanford CME295 · 1 h 47 min
- [LLaMA explained: KV-Cache, Rotary Positional Embedding, RMS Norm, Grouped Query Attention, SwiGLU](https://www.youtube.com/watch?v=Mn_9W1nCFLo) — Umar Jamil · 35 min · watch 0:00 → 35:00

*2 h 22 min of video this week (≈ 1 h 54 min at 1.25×)*

- **Do:** Read the Llama 3 paper's architecture section and list every change from GPT-2 (RMSNorm, SwiGLU, RoPE, grouped-query attention).

<a id="week-143"></a>

#### Week 143 · part 2 of 3 · §23

- [LLaMA explained: KV-Cache, Rotary Positional Embedding, RMS Norm, Grouped Query Attention, SwiGLU](https://www.youtube.com/watch?v=Mn_9W1nCFLo&t=2100s) — Umar Jamil · 36 min · watch 35:00 → 1:10:55
- [Demystifying Mixtral of Experts](https://www.youtube.com/watch?v=RcJ1YXHLv5o) — Stanford CS25 · 1 h 5 min
- [Qwen3 Technical Report](https://www.youtube.com/watch?v=47IVqXuYYzI) — Keyur · 16 min
- [Gemma 3 architecture and design](https://www.youtube.com/watch?v=Qwfsj-oM_CE) — Google for Developers · 10 min
- [Deepdive into Gemma 3](https://www.youtube.com/watch?v=FagNt06rSBk) — Google for Developers · 27 min

*2 h 32 min of video this week (≈ 2 h 2 min at 1.25×)*

- **Do:** Load the configs of Llama, Qwen3, Gemma 3 and Mistral/Mixtral from Hugging Face and fill a comparison table: layers, heads, KV heads, context length, vocabulary, MoE, attention type.

<a id="week-144"></a>

#### Week 144 · part 3 of 3 · §23

- [How DeepSeek Rewrote the Transformer \[MLA\]](https://www.youtube.com/watch?v=0VLAoVGf_74) — Welch Labs · 18 min
- [How do thinking and reasoning models work?](https://www.youtube.com/watch?v=xCRvOUykOX0) — Google for Developers · 13 min
- [Large Language Model Reasoning, Denny Zhou of Google Deepmind](https://www.youtube.com/watch?v=ebnX5Ur1hBk) — Stanford CS25 · 1 h 6 min
- [From 46% to 90%: Fine-Tuning Tiny LLMs for On-Device Agents — Cormac Brick, Google](https://www.youtube.com/watch?v=-TiET_K-E_g) — AI Engineer · 21 min
- [LangExtract - Google's New Library for NLP Tasks](https://www.youtube.com/watch?v=t-53fouKqWI) — Sam Witteveen · 20 min

*2 h 19 min of video this week (≈ 1 h 51 min at 1.25×)*

- **Do:** Run a small reasoning model locally with Ollama and compare thinking vs direct answers on 10 maths questions; run a 1–3B model on a laptop or phone and measure tokens per second; extract structured data from text with LangExtract.

<a id="phase-gen"></a>

## Generative & multimodal AI

*Part 6 · Generative AI · §24, §25 · weeks 145–158 (14 weeks)*

**Deliverable:** A diffusion model you trained (flow matching on images), a CLIP-style retrieval demo, and a speech pipeline (Whisper ASR + TTS).

Stanford CS236 and MIT 6.S184 (2026) for the theory of generative models; CS231N, CS25 and specialist talks for vision, audio and video.

### Generative modelling: densities, VAEs, GANs, diffusion & flow matching — weeks 145–150 (§24)

- [CS236 notes](https://deepgenerativemodels.github.io/)
- [MIT 6.S184 course site & labs](https://diffusion.csail.mit.edu/)
- [diffusers docs](https://huggingface.co/docs/diffusers)

<a id="week-145"></a>

#### Week 145 · part 1 of 6 · §24

- [Lecture 1 - Introduction](https://www.youtube.com/watch?v=XZ0PMRWXBEU) — Stanford CS236 · 57 min
- [Lecture 4 - Maximum Likelihood Learning](https://www.youtube.com/watch?v=bt3dqcbMLa0) — Stanford CS236 · 1 h 24 min

*2 h 21 min of video this week (≈ 1 h 53 min at 1.25×)*

- **Do:** Fit a Gaussian mixture by maximum likelihood; train a small autoregressive model on binarised MNIST pixels.

<a id="week-146"></a>

#### Week 146 · part 2 of 6 · §24

- [Lecture 5 - VAEs](https://www.youtube.com/watch?v=MAGBUh77bNg) — Stanford CS236 · 1 h 21 min
- [Lecture 9 - GANs](https://www.youtube.com/watch?v=3Zv-gokhLu8) — Stanford CS236 · 39 min · watch 0:00 → 39:00

*2 h of video this week (≈ 1 h 36 min at 1.25×)*

- **Do:** Derive the VAE's ELBO on paper; train a DCGAN on MNIST or CelebA with the PyTorch tutorial.

<a id="week-147"></a>

#### Week 147 · part 3 of 6 · §24

- [Lecture 9 - GANs](https://www.youtube.com/watch?v=3Zv-gokhLu8&t=2340s) — Stanford CS236 · 40 min · watch 39:00 → 1:18:40
- [But how do AI images and videos actually work? \| Guest video by Welch Labs](https://www.youtube.com/watch?v=iv-5mZ_9CPY) — 3Blue1Brown · 37 min
- [Diffusion Models: DDPM \| Generative AI Animated](https://www.youtube.com/watch?v=EhndHhIvWWw) — Deepia · 32 min
- [Lecture 01 - Flow and Diffusion Models (2026)](https://www.youtube.com/watch?v=9eJQQVrUUoI) — MIT 6.S184 · 39 min · watch 0:00 → 39:00

*2 h 28 min of video this week (≈ 1 h 58 min at 1.25×)*

- **Do:** Implement the DDPM forward noising process and visualise it; train a tiny DDPM on 2-D toy data.

<a id="week-148"></a>

#### Week 148 · part 4 of 6 · §24

- [Lecture 01 - Flow and Diffusion Models (2026)](https://www.youtube.com/watch?v=9eJQQVrUUoI&t=2340s) — MIT 6.S184 · 39 min · watch 39:00 → 1:18:03
- [Lecture 02: Flow Matching (2026)](https://www.youtube.com/watch?v=PNkMKWW8Khw) — MIT 6.S184 · 1 h 23 min

*2 h 2 min of video this week (≈ 1 h 38 min at 1.25×)*

- **Do:** Do the MIT 6.S184 labs on flow and diffusion models: implement flow matching on 2-D data.

<a id="week-149"></a>

#### Week 149 · part 5 of 6 · §24

- [Lecture 03A - Score Functions (2026)](https://www.youtube.com/watch?v=ngC3QnYSVNM) — MIT 6.S184 · 46 min
- [Lecture 03B - Classifier-free Guidance (2026)](https://www.youtube.com/watch?v=8oWZ1bHwyRI) — MIT 6.S184 · 39 min
- [How AI Image Generators Work (Stable Diffusion / Dall-E) - Computerphile](https://www.youtube.com/watch?v=1CIpzeNxIhU) — Computerphile · 18 min
- [How does Stable Diffusion work? – Latent Diffusion Models EXPLAINED](https://www.youtube.com/watch?v=J87hffSMB60) — AI Coffee Break with Letitia · 13 min
- [controlnet paper explained - Adding Conditional Control to Text-to-Image Diffusion Models](https://www.youtube.com/watch?v=WgrmCVa35ws) — AI Bites · 13 min

*2 h 9 min of video this week (≈ 1 h 44 min at 1.25×)*

- **Do:** Generate images with Stable Diffusion in diffusers; vary the guidance scale, sampler and number of steps; try image-to-image and ControlNet with an edge map.

<a id="week-150"></a>

#### Week 150 · part 6 of 6 · §24 · project week

No new videos: the whole week goes to the project.

- **Do:** Project — diffusion / flow matching: train a class-conditional flow-matching (or DDPM) U-Net on Fashion-MNIST or CIFAR-10 with classifier-free guidance; show samples per class and how guidance strength changes them.

### Video, audio, music & speech generation; multimodal generation — weeks 151–152 (§24)

_The neural-codec video comes from a smaller channel; it was kept because it explains audio tokenisation clearly._

<a id="week-151"></a>

#### Week 151 · part 1 of 2 · §24

- [Transformers for Video Generation, Andrew Brown of Meta](https://www.youtube.com/watch?v=YGHF8_tf--g) — Stanford CS25 · 1 h 14 min
- [Audio Research: Transformers for Applications in Audio, Speech, Music](https://www.youtube.com/watch?v=wvE2n8u3drA) — Stanford CS25 · 48 min
- [Can Speech Be Tokenized Like Text? A Brief Exploration of Neural Codec Models](https://www.youtube.com/watch?v=eWAJZfD-aR0) — Priyam Mazumdar · 40 min

*2 h 42 min of video this week (≈ 2 h 10 min at 1.25×)*

- **Do:** Run an open text-to-video model with diffusers on Colab; encode and decode audio with a neural codec (EnCodec) at several bitrates and listen to the difference.

<a id="week-152"></a>

#### Week 152 · part 2 of 2 · §24

- [Exploring the creative potential of deep learning through music — Adam Roberts (Google Magenta)](https://www.youtube.com/watch?v=jADIVqTut5E) — Algorithmic Art Assembly · 44 min
- [Text-to-Speech & Voice Cloning Course: Neural TTS Revolution](https://www.youtube.com/watch?v=4Lbox-d0UcE) — Valerio Velardo - The Sound of AI · 41 min
- [Why TTS Models Now Look Like LLMs — Samuel Humeau, Mistral](https://www.youtube.com/watch?v=3jGAU2sbAyY) — AI Engineer · 22 min
- [From Language Models to Native Multimodal Intelligence](https://www.youtube.com/watch?v=NDdc39KYqDU) — Stanford CS25 · 1 h 5 min

*2 h 52 min of video this week (≈ 2 h 18 min at 1.25×)*

- **Do:** Generate music with MusicGen; synthesise speech with an open TTS model and clone your own voice (only ever your own).

### Multimodal AI: vision, OCR, ViT, CLIP, audio, speech, video, VLMs — weeks 153–158 (§25)

_The x-vector speaker-recognition talk comes from a smaller channel; the rest are Stanford, MIT, Google and specialist lectures._

- [Hugging Face audio course](https://huggingface.co/learn/audio-course)
- [Hugging Face computer-vision course](https://huggingface.co/learn/computer-vision-course)
- [Ultralytics YOLO docs](https://docs.ultralytics.com/)

<a id="week-153"></a>

#### Week 153 · part 1 of 6 · §25

- [Object Localization](https://www.youtube.com/watch?v=GSwYGkTfOKk) — DeepLearning.AI · Andrew Ng · 12 min
- [Landmark Detection](https://www.youtube.com/watch?v=rRB9iymNy1w) — DeepLearning.AI · Andrew Ng · 6 min
- [Object Detection](https://www.youtube.com/watch?v=5e5pjeojznk) — DeepLearning.AI · Andrew Ng · 6 min
- [Convolutional Implementation Sliding Windows](https://www.youtube.com/watch?v=XdsmlBGOK-k) — DeepLearning.AI · Andrew Ng · 11 min
- [Intersection Over Union](https://www.youtube.com/watch?v=ANIzQ5G-XPE) — DeepLearning.AI · Andrew Ng · 4 min
- [Nonmax Suppression](https://www.youtube.com/watch?v=VAo84c1hQX8) — DeepLearning.AI · Andrew Ng · 8 min
- [Anchor Boxes](https://www.youtube.com/watch?v=RTlwl2bv0Tg) — DeepLearning.AI · Andrew Ng · 10 min
- [YOLO Algorithm](https://www.youtube.com/watch?v=9s_FpMpdYW8) — DeepLearning.AI · Andrew Ng · 7 min
- [Region Proposals](https://www.youtube.com/watch?v=6ykvU9WuIws) — DeepLearning.AI · Andrew Ng · 6 min
- [Lecture 9: Object Detection, Image Segmentation, Visualizing](https://www.youtube.com/watch?v=PTypu6GqEd4) — Stanford CS231N · 1 h 14 min

*2 h 24 min of video this week (≈ 1 h 55 min at 1.25×)*

- **Do:** Run YOLO object detection and SAM segmentation on your own photos; compute IoU and non-max suppression by hand for 3 boxes.

<a id="week-154"></a>

#### Week 154 · part 2 of 6 · §25

- [Optical Character Recognition (OCR)](https://www.youtube.com/watch?v=or8AcS6y1xg) — IBM Technology · 6 min
- [Vision Transformer (ViT) - An image is worth 16x16 words \| Paper Explained](https://www.youtube.com/watch?v=j6kuz_NqkG0) — Aleksa Gordić - The AI Epiphany · 25 min
- [How AI 'Understands' Images (CLIP) - Computerphile](https://www.youtube.com/watch?v=KcSXcpluDe4) — Computerphile · 18 min
- [Lecture 16: Vision and Language](https://www.youtube.com/watch?v=mQOK0Mfyrkk) — Stanford CS231N · 1 h 10 min

*1 h 59 min of video this week (≈ 1 h 35 min at 1.25×)*

- **Do:** Implement ViT patch embedding in PyTorch; classify images zero-shot with CLIP; caption images and read a scanned page with a vision-language model or Tesseract OCR.

<a id="week-155"></a>

#### Week 155 · part 3 of 6 · §25

- [From Large Language Models to Large Multimodal Models](https://www.youtube.com/watch?v=cYfKQ6YG9Qo) — Stanford CS25 · 1 h 20 min
- [Sound and Waveforms](https://www.youtube.com/watch?v=bnHHVo3j124) — Valerio Velardo · The Sound of AI · 27 min
- [Demystifying the Fourier Transform: The Intuition](https://www.youtube.com/watch?v=XQ45IgG6rJ4) — Valerio Velardo · The Sound of AI · 37 min

*2 h 24 min of video this week (≈ 1 h 55 min at 1.25×)*

- **Do:** Ask a small vision-language model (for example Qwen2.5-VL or SmolVLM) questions about images; load audio with librosa and compute its Fourier transform.

<a id="week-156"></a>

#### Week 156 · part 4 of 6 · §25

- [Short-Time Fourier Transform Explained Easily](https://www.youtube.com/watch?v=-Yxj3yfvY-4) — Valerio Velardo · The Sound of AI · 35 min
- [Mel Spectrograms Explained Easily](https://www.youtube.com/watch?v=9GHCiiDLHQ4) — Valerio Velardo · The Sound of AI · 31 min
- [MIT 6.S191: Automatic Speech Recognition](https://www.youtube.com/watch?v=sR6_bZ6VkAg) — MIT 6.S191 · 42 min
- [Whisper Paper Explained: Robust Speech Recognition via Large-Scale Weak Supervision](https://www.youtube.com/watch?v=Kh058oMt-08) — Aladdin Persson · 33 min

*2 h 20 min of video this week (≈ 1 h 52 min at 1.25×)*

- **Do:** Compute STFTs and mel spectrograms with librosa; transcribe audio with Whisper and measure the word error rate with jiwer.

<a id="week-157"></a>

#### Week 157 · part 5 of 6 · §25

- [X-vectors: Robust DNN embeddings for speaker recognition](https://www.youtube.com/watch?v=8nZjiXEdMH0) — MLOps · 22 min
- [Audio Processing with Large Language Models - Tara Sainath](https://www.youtube.com/watch?v=UX2bXCnFAdI) — ConvAI_RG (Conversational AI Reading Group) · 52 min
- [Lecture 10: Video Understanding](https://www.youtube.com/watch?v=wElqklprhPE) — Stanford CS231N · 1 h 9 min

*2 h 23 min of video this week (≈ 1 h 54 min at 1.25×)*

- **Do:** Verify two speakers with speaker embeddings (SpeechBrain); classify a short video clip with a pretrained video model such as VideoMAE.

<a id="week-158"></a>

#### Week 158 · part 6 of 6 · §25 · project week

No new videos: the whole week goes to the project.

- **Do:** Project — multimodal demo: a voice assistant (Whisper → LLM → TTS) or a CLIP image search over your own photos, with a Gradio interface on Hugging Face Spaces.

<a id="phase-infra"></a>

## AI infrastructure: cloud, distributed training & serving

*Part 8 · Infrastructure · §29, §30, §31 · weeks 159–172 (14 weeks)*

**Deliverable:** A model served behind a FastAPI/vLLM endpoint in Docker on Kubernetes with autoscaling, streaming, caching, rate limits and monitoring — and a multi-GPU training run with DDP/FSDP.

Infrastructure comes before agents so your agent projects can run on your own served models. Linux, Bash and Git from §29 were covered in the Python phase.

### Cloud & infrastructure: virtualisation, Docker, Kubernetes, clouds, storage, databases, APIs — weeks 159–161 (§29)

- [Docker get-started guide](https://docs.docker.com/get-started/)
- [Kubernetes basics tutorial](https://kubernetes.io/docs/tutorials/kubernetes-basics/)
- [kind (local Kubernetes)](https://kind.sigs.k8s.io/)
- [AWS free tier](https://aws.amazon.com/free/)
- [Google Cloud free tier](https://cloud.google.com/free)
- [Azure free account](https://azure.microsoft.com/free/)

<a id="week-159"></a>

#### Week 159 · part 1 of 3 · §29

- [Virtualization Explained](https://www.youtube.com/watch?v=FZR0rG3HKIk) — IBM Technology · 5 min
- [What is a Hypervisor?](https://www.youtube.com/watch?v=LMAEbB2a50M) — IBM Technology · 7 min
- [Containers vs VMs: What's the difference?](https://www.youtube.com/watch?v=cjXI-yxqGTI) — IBM Technology · 8 min
- [Docker Crash Course for Absolute Beginners \[NEW\]](https://www.youtube.com/watch?v=pg19Z8LL06w) — TechWorld with Nana · 1 h 8 min
- [Ultimate Docker Compose Tutorial](https://www.youtube.com/watch?v=SXwC9fSwct8) — TechWorld with Nana · 1 h 3 min

*2 h 31 min of video this week (≈ 2 h 1 min at 1.25×)*

- **Do:** Put your house-price model in a FastAPI app with a Dockerfile; add a Postgres service with Docker Compose.

<a id="week-160"></a>

#### Week 160 · part 2 of 3 · §29

- [Kubernetes Crash Course for Absolute Beginners \[NEW\]](https://www.youtube.com/watch?v=s_o8dwzRlu4) — TechWorld with Nana · 1 h 12 min
- [Cloud Computing Explained \| IaaS SaaS PaaS](https://www.youtube.com/watch?v=lex-DYi1UpU) — CertBros · 12 min
- [Top 50+ AWS Services Explained in 10 Minutes](https://www.youtube.com/watch?v=JIbIYCM48to) — Fireship · 12 min
- [Top 40 Google Cloud Services In 30 MINUTES \[Full Guide\]](https://www.youtube.com/watch?v=CTIJWijru9E) — Vishakha Sadhwani · 30 min
- [AZ-900 Episode 1 \| Cloud Computing and Vocabulary \| Microsoft Azure Fundamentals Full Course](https://www.youtube.com/watch?v=Pt9LelJ0fL0) — Adam Marczak - Azure for Everyone · 10 min
- [Block vs. File Storage](https://www.youtube.com/watch?v=PmxWTTpXNLI) — IBM Technology · 11 min
- [What is Object Storage?](https://www.youtube.com/watch?v=ZfTOQJlLsAs) — IBM Technology · 10 min

*2 h 37 min of video this week (≈ 2 h 5 min at 1.25×)*

- **Do:** Run a local Kubernetes cluster with kind or minikube; deploy your container with a Deployment and a Service and scale it; upload files to S3 or Google Cloud Storage on a free tier.

<a id="week-161"></a>

#### Week 161 · part 3 of 3 · §29

- [PostgreSQL Crash Course for Beginners (Learn Postgres in 1.5 Hours)](https://www.youtube.com/watch?v=l1X9_4NsnyI) — Caleb Curry · 1 h 23 min
- [Redis Crash Course](https://www.youtube.com/watch?v=jgpVdJB2sKQ) — Web Dev Simplified · 28 min
- [HTTP Crash Course & Exploration](https://www.youtube.com/watch?v=iYM2zFP3Zn0) — Traversy Media · 38 min
- [What Is REST API? Examples And How To Use It: Crash Course System Design #3](https://www.youtube.com/watch?v=-mN3VyJuCjM) — ByteByteGo · 5 min
- [APIs Explained in 6 Minutes!](https://www.youtube.com/watch?v=hltLrjabkiY) — ByteByteGo · 7 min

*2 h 41 min of video this week (≈ 2 h 9 min at 1.25×)*

- **Do:** Query Postgres from Python; cache responses in Redis; design a REST API for your model with OpenAPI docs and call it over HTTPS.

### Distributed training: data, tensor, pipeline & expert parallelism — weeks 162–166 (§30)

- [PyTorch DDP tutorial series](https://pytorch.org/tutorials/beginner/ddp_series_intro.html)
- [PyTorch FSDP tutorial](https://pytorch.org/tutorials/intermediate/FSDP_tutorial.html)
- [DeepSpeed](https://www.deepspeed.ai/)
- [The Ultra-Scale Playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook)

<a id="week-162"></a>

#### Week 162 · part 1 of 5 · §30

- [Lecture 7: Parallelism 1](https://www.youtube.com/watch?v=l1RJcDjzK8M) — Stanford CS336 · 1 h 25 min
- [Lecture 8: Parallelism 2](https://www.youtube.com/watch?v=LHpr5ytssLo) — Stanford CS336 · 1 h 15 min

*2 h 40 min of video this week (≈ 2 h 8 min at 1.25×)*

- **Do:** Work out by hand the memory per GPU of a 7B model under data, tensor and pipeline parallelism; do the CS336 assignment-2 parts that need no cluster.

<a id="week-163"></a>

#### Week 163 · part 2 of 5 · §30

- [All-Gather, All-Reduce, Reduce-Scatter, All-to-All: Why Each Exists](https://www.youtube.com/watch?v=69itccnFvjY) — Deep Optimus · 7 min
- [Part 1: Welcome to the Distributed Data Parallel (DDP) Tutorial Series](https://www.youtube.com/watch?v=-K3bZYHYHEA) — PyTorch · 2 min
- [Part 2: What is Distributed Data Parallel (DDP)](https://www.youtube.com/watch?v=Cvdhwx-OBBo) — PyTorch · 3 min
- [Part 3: Multi-GPU training with DDP (code walkthrough)](https://www.youtube.com/watch?v=-LAtx9Q6DA8) — PyTorch · 10 min
- [Part 4: Multi-GPU DDP Training with Torchrun (code walkthrough)](https://www.youtube.com/watch?v=9kIvQOiwYzg) — PyTorch · 11 min
- [Part 5: Multinode DDP Training with Torchrun (code walkthrough)](https://www.youtube.com/watch?v=KaAJtI1T2x4) — PyTorch · 9 min
- [Part 6: Training a GPT-like model with DDP (code walkthrough)](https://www.youtube.com/watch?v=XFsFDGKZHh4) — PyTorch · 15 min
- [Part 1: Accelerate your training speed with the FSDP Transformer wrapper](https://www.youtube.com/watch?v=HQeKwCsnH4k) — PyTorch · 5 min
- [Part 2: Increase your training throughput with FSDP activation checkpointing](https://www.youtube.com/watch?v=5B4d0FuxSQc) — PyTorch · 4 min
- [Part 3: FSDP Mixed Precision training](https://www.youtube.com/watch?v=-caN92JtKqA) — PyTorch · 7 min
- [Part 4: FSDP Sharding Strategies](https://www.youtube.com/watch?v=a3iW6Cggccw) — PyTorch · 6 min
- [Part 5: Loading and saving models with FSDP full state dictionary](https://www.youtube.com/watch?v=3HeGBJamfAs) — PyTorch · 11 min
- [Part 6: Loading and saving models with FSDP local state dictionary](https://www.youtube.com/watch?v=uBLgprhJn_8) — PyTorch · 5 min
- [Part 7: FSDP Backwards Prefetching](https://www.youtube.com/watch?v=sDM56HOziE4) — PyTorch · 6 min
- [Part 8: Maximizing GPU Throughput with FSDP](https://www.youtube.com/watch?v=NfZeeR7bISk) — PyTorch · 6 min
- [Part 9: Fine tuning models with FSDP](https://www.youtube.com/watch?v=BCGP9UtWWzk) — PyTorch · 6 min
- [Part 10: PyTorch FSDP, End to End Walkthrough](https://www.youtube.com/watch?v=PjEwLgyzuzQ) — PyTorch · 14 min
- [How Fully Sharded Data Parallel (FSDP) works?](https://www.youtube.com/watch?v=By_O0k102PY) — Ahmed Taha · 33 min

*2 h 42 min of video this week (≈ 2 h 9 min at 1.25×)*

- **Do:** Write all-reduce with torch.distributed on CPU (gloo, 4 processes); convert your Fashion-MNIST script to DDP and launch it with torchrun; wrap a model in FSDP.

<a id="week-164"></a>

#### Week 164 · part 3 of 5 · §30

- [Ultimate guide to scaling ML models: Megatron-LM, ZeRO, DeepSpeed](https://www.youtube.com/watch?v=hc0u4avAkuM) — Aleksa Gordić - The AI Epiphany · 1 h 23 min
- [Lecture 17: NCCL](https://www.youtube.com/watch?v=T22e3fgit-A) — GPU MODE · 1 h

*2 h 23 min of video this week (≈ 1 h 54 min at 1.25×)*

- **Do:** Train with FSDP or DeepSpeed ZeRO-2/3 on Kaggle's free 2-GPU notebooks and compare memory per GPU; profile the time spent in NCCL communication.

<a id="week-165"></a>

#### Week 165 · part 4 of 5 · §30

- [The Ultra-Scale Talk: Scaling Training to Thousands of GPUs](https://www.youtube.com/watch?v=I5BKi32IEa8) — Stanford CS25 · 1 h 2 min
- [Building a GPU cluster for AI](https://www.youtube.com/watch?v=rfu5FwncZ6s) — Lambda · 56 min
- [What Is an AI Networking Fabric? GPU Clusters, RDMA, InfiniBand & NVLink Explained](https://www.youtube.com/watch?v=7Lr8aTILCUk) — The Network Fixer · 9 min
- [Slurm Basics](https://www.youtube.com/watch?v=49DzPT9HFJM) — Center for High Performance Computing · 15 min
- [Fault Tolerance Training at Pinterest - Chia-Wei Chen & Karthik Anantha Padmanabhan, Pinterest](https://www.youtube.com/watch?v=H-slZ-dfAjo) — PyTorch Foundation · 28 min

*2 h 51 min of video this week (≈ 2 h 17 min at 1.25×)*

- **Do:** Read the Ultra-Scale Playbook's sections on 5-D parallelism; write a Slurm batch script for a 2-node torchrun job and add checkpoint-and-resume so training survives a crash.

<a id="week-166"></a>

#### Week 166 · part 5 of 5 · §30 · project week

No new videos: the whole week goes to the project.

- **Do:** Project — multi-GPU training: train your GPT from the LLM phase with DDP and then FSDP on 2+ GPUs (Kaggle's 2×T4 or a rented cloud node), with checkpointing and resume; report throughput, memory and scaling efficiency.

### Model serving: vLLM, TGI, Triton, Ray, Kubernetes, gateways, streaming, monitoring — weeks 167–172 (§31)

- [vLLM docs](https://docs.vllm.ai/)
- [Text Generation Inference docs](https://huggingface.co/docs/text-generation-inference)
- [Ray Serve docs](https://docs.ray.io/en/latest/serve/index.html)
- [KServe](https://kserve.github.io/website/)
- [LiteLLM docs](https://docs.litellm.ai/)
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/course/2022/)
- [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp)

<a id="week-167"></a>

#### Week 167 · part 1 of 6 · §31

- [Lecture 05: Deployment](https://www.youtube.com/watch?v=W3hKjXg7fXM) — Full Stack Deep Learning · 57 min
- [How to Deploy ML Solutions with FastAPI, Docker, & AWS](https://www.youtube.com/watch?v=pJ_nCklQ65w) — Shaw Talebi · 29 min
- [vLLM: Easy, Fast, and Cheap LLM Serving for Everyone - Simon Mo, vLLM](https://www.youtube.com/watch?v=Tv71-g75OgU) — PyTorch Foundation · 25 min
- [How to Self-Host an LLM: Local AI Inference with vLLM](https://www.youtube.com/watch?v=OuBxnfPA15g) — IBM Developer and IBM Technology · 11 min
- [Hugging Face Text Generation Inference (TGI): Deploy and Serve Your LLM Model Efficiently](https://www.youtube.com/watch?v=m_iPBW1f780) — Nayankumar Gajjar · 6 min

*2 h 8 min of video this week (≈ 1 h 43 min at 1.25×)*

- **Do:** Serve an open model with vLLM's OpenAI-compatible server and with TGI; call both with the OpenAI Python client.

<a id="week-168"></a>

#### Week 168 · part 2 of 6 · §31

- [Serve PyTorch Models at Scale with Triton Inference Server](https://www.youtube.com/watch?v=Dty23tvTUDo) — Ram Vegiraju · 22 min
- [Ray in 30 min](https://www.youtube.com/watch?v=4Rbd_1Kb2qU) — Zachary Huang · 29 min
- [Enabling Cost-Efficient LLM Serving with Ray Serve](https://www.youtube.com/watch?v=TJ5K1CO9Wbs) — Anyscale · 30 min
- [Kubernetes Autoscaling: HPA vs. VPA vs. Keda vs. CA vs. Karpenter vs. Fargate](https://www.youtube.com/watch?v=hsJ2qtwoWZw) — Anton Putra · 15 min
- [Model Serving with KServe: A Complete Guide to Kubernetes-Native Inference](https://www.youtube.com/watch?v=qSIhO0EDsoA) — ServiceFoundry · 18 min
- [What is API Gateway?](https://www.youtube.com/watch?v=6ULyxuHKxg8) — ByteByteGo · 3 min
- [LiteLLM AI Gateway: Routing, API Keys, Budgets, and Guardrails for Local and Cloud Models](https://www.youtube.com/watch?v=Nk7qDiLHyuU) — Paul Zuradzki · 9 min
- [What is a LOAD BALANCER really about?](https://www.youtube.com/watch?v=LQuuoHTyYz8) — ByteByteGo · 7 min

*2 h 14 min of video this week (≈ 1 h 47 min at 1.25×)*

- **Do:** Serve a model with Triton or Ray Serve; deploy with KServe on your local cluster with a Horizontal Pod Autoscaler; put LiteLLM in front as a gateway with API keys and routing.

<a id="week-169"></a>

#### Week 169 · part 3 of 6 · §31

- [Top 6 Load Balancing Algorithms Every Developer Should Know](https://www.youtube.com/watch?v=dBmxNsS3BGE) — ByteByteGo · 5 min
- [Cache Systems Every Developer Should Know](https://www.youtube.com/watch?v=dGAgxozNWFE) — ByteByteGo · 6 min
- [Rate Limiter System Design: Token Bucket, Leaky Bucket, Scaling](https://www.youtube.com/watch?v=YXkOdWBwqaA) — ByteByteGo · 8 min
- [Server-Sent Events Crash Course](https://www.youtube.com/watch?v=4HlNv1qpZFY) — Hussein Nasser · 30 min
- [Streaming LLM Responses with FastAPI](https://www.youtube.com/watch?v=xTTtqwGWemw) — Irtiza Hafiz · 11 min
- [4.5 - Batch: Preparing a scoring script](https://www.youtube.com/watch?v=18Lbaaeigek) — DataTalksClub MLOps Zoomcamp · 26 min
- [5.1 - Intro to ML monitoring](https://www.youtube.com/watch?v=SQ0jBwd_3kk) — DataTalksClub MLOps Zoomcamp · 12 min
- [Machine Learning Model Drift - Concept Drift & Data Drift in ML - Explanation](https://www.youtube.com/watch?v=QJTRNxUxmuc) — 1littlecoder · 10 min
- [Lab 08: Monitoring](https://www.youtube.com/watch?v=-mKzxSC0r7w) — Full Stack Deep Learning · 31 min

*2 h 19 min of video this week (≈ 1 h 51 min at 1.25×)*

- **Do:** Add token streaming (server-sent events), a token-bucket rate limiter and a Redis response cache to your FastAPI endpoint; write a batch-scoring job; add drift and latency monitoring.

<a id="week-170"></a>

#### Week 170 · part 4 of 6 · §31

- [Deep Dive: Optimizing LLM inference](https://www.youtube.com/watch?v=hMs8VNRy5Ys) — Julien Simon · 36 min
- [Serving Transformers: Lessons from the Trenches](https://www.youtube.com/watch?v=ZUdIsRZhWXI) — Stanford CS25 · 1 h 23 min

*1 h 59 min of video this week (≈ 1 h 35 min at 1.25×)*

- **Do:** Tune vLLM for cost: compare throughput and cost per million tokens across batch sizes, quantised weights and GPU types.

<a id="week-171"></a>

#### Week 171 · part 5 of 6 · §31 · project week

No new videos: the whole week goes to the project.

- **Do:** Project — serving stack (week 1 of 2): serve your fine-tuned model with vLLM in Docker on Kubernetes, behind a FastAPI or LiteLLM gateway with streaming, authentication and rate limits.

<a id="week-172"></a>

#### Week 172 · part 6 of 6 · §31 · project week

No new videos: the whole week goes to the project.

- **Do:** Project — serving stack (week 2 of 2): add autoscaling, a Redis cache, logging and Prometheus + Grafana dashboards (latency, tokens per second, GPU use); load-test with Locust; version models in the MLflow registry; write a runbook.

<a id="phase-agents"></a>

## AI agents & autonomous systems

*Part 7 · Agents · §26, §27, §28 · weeks 173–194 (22 weeks)*

**Deliverable:** Five agent projects: a personal research assistant, an AI search engine, a coding assistant on an open model, a multi-agent research system and an assistant with user-controlled memory.

The capstone: it uses everything before it. Anthropic, Andrew Ng and the UC Berkeley agent MOOCs give the ideas; the framework videos give the tools.

### Agent foundations: loops, tools, structured output, planning, memory, retrieval, evals, safety — weeks 173–179 (§26)

- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)
- [Berkeley LLM Agents MOOC](https://llmagents-learning.org/f24)
- [Hugging Face agents course](https://huggingface.co/learn/agents-course)
- [Pydantic docs](https://docs.pydantic.dev/)
- [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/)

<a id="week-173"></a>

#### Week 173 · part 1 of 7 · §26

- [LLM Agents: History & Overview by Shunyu Yao](https://www.youtube.com/watch?v=RM6ZArd2nVc) — UC Berkeley LLM Agents MOOC · 1 h 9 min
- [How We Build Effective Agents: Barry Zhang, Anthropic](https://www.youtube.com/watch?v=D7_ipDqhtwk) — AI Engineer · 15 min
- [What's next for AI agentic workflows ft. Andrew Ng of AI Fund](https://www.youtube.com/watch?v=sal78ACtGTc) — Sequoia Capital · 14 min
- [What is Tool Calling? Connecting LLMs to Your Data](https://www.youtube.com/watch?v=h8gMhXYAv1k) — IBM Technology · 5 min
- [LLM Function Calling - AI Tools Deep Dive](https://www.youtube.com/watch?v=gMeTK6zzaO4) — Adam Lucek · 31 min

*2 h 14 min of video this week (≈ 1 h 47 min at 1.25×)*

- **Do:** Write an agent loop from scratch in about 100 lines, with no framework: an LLM that calls a calculator and a web-search tool until it can answer.

<a id="week-174"></a>

#### Week 174 · part 2 of 7 · §26

- [Pydantic is all you need: Jason Liu](https://www.youtube.com/watch?v=yj-wSRJwrrc) — AI Engineer · 18 min
- [LLM Reasoning by Denny Zhou](https://www.youtube.com/watch?v=QL-FS_Zcmyo) — UC Berkeley LLM Agents MOOC · 1 h 4 min
- [RAG From Scratch: Part 1 (Overview)](https://www.youtube.com/watch?v=wd7TZ4w1mSw) — LangChain · 5 min
- [RAG From Scratch: Part 2 (Indexing)](https://www.youtube.com/watch?v=bjb_EMsTDKI) — LangChain · 5 min
- [RAG From Scratch: Part 3 (Retrieval)](https://www.youtube.com/watch?v=LxNVgdIz9sU) — LangChain · 5 min
- [RAG From Scratch: Part 4 (Generation)](https://www.youtube.com/watch?v=Vw52xyyFsB8) — LangChain · 6 min
- [RAG from scratch: Part 5 (Query Translation -- Multi Query)](https://www.youtube.com/watch?v=JChPi0CRnDY) — LangChain · 6 min
- [RAG from scratch: Part 6 (Query Translation -- RAG Fusion)](https://www.youtube.com/watch?v=77qELPbNgxA) — LangChain · 6 min
- [RAG from scratch: Part 7 (Query Translation -- Decomposition)](https://www.youtube.com/watch?v=h0OPWlEOank) — LangChain · 7 min
- [RAG from scratch: Part 8 (Query Translation -- Step Back)](https://www.youtube.com/watch?v=xn1jEjRyJ2U) — LangChain · 7 min

*2 h 9 min of video this week (≈ 1 h 43 min at 1.25×)*

- **Do:** Return structured output validated with Pydantic; build a minimal RAG pipeline: chunk, embed, store in Chroma, retrieve, answer with sources.

<a id="week-175"></a>

#### Week 175 · part 3 of 7 · §26

- [RAG from scratch: Part 9 (Query Translation -- HyDE)](https://www.youtube.com/watch?v=SaDzIVkYqyY) — LangChain · 5 min
- [RAG from scratch: Part 10 (Routing)](https://www.youtube.com/watch?v=pfpIndq7Fi8) — LangChain · 7 min
- [RAG from scratch: Part 11 (Query Structuring)](https://www.youtube.com/watch?v=kl6NwWYxvbM) — LangChain · 6 min
- [RAG from scratch: Part 12 (Multi-Representation Indexing)](https://www.youtube.com/watch?v=gTCU9I6QqCE) — LangChain · 7 min
- [RAG From Scratch: Part 13 (RAPTOR)](https://www.youtube.com/watch?v=z_6EeA2LDSw) — LangChain · 8 min
- [RAG From Scratch: Part 14 (ColBERT)](https://www.youtube.com/watch?v=cN6S0Ehm7_8) — LangChain · 7 min
- [Reasoning, Memory & Planning of Language Agents by Yu Su](https://www.youtube.com/watch?v=zvI4UN2_i-w) — UC Berkeley Advanced LLM Agents MOOC · 1 h 33 min

*2 h 12 min of video this week (≈ 1 h 46 min at 1.25×)*

- **Do:** Add query rewriting, routing and re-ranking to your RAG; add a planning step that splits a task into sub-tasks, and a reflection step that critiques the draft answer.

<a id="week-176"></a>

#### Week 176 · part 4 of 7 · §26

- [Stateful agents and long-term memory — Charles Packer (Letta / MemGPT)](https://www.youtube.com/watch?v=E0k9Ppq6yXY) — AI Engineer · 1 h 20 min
- [LangGraph interrupt: Making it easier to build human-in-the-loop agents](https://www.youtube.com/watch?v=6t7YJcEFUIY) — LangChain · 8 min
- [Tips for building AI agents](https://www.youtube.com/watch?v=LP5OCa20Zpg) — Anthropic · 18 min
- [A Deep Dive on LLM Evaluation](https://www.youtube.com/watch?v=IsZVCnViwhk) — Hamel Husain · 25 min · watch 0:00 → 25:00

*2 h 11 min of video this week (≈ 1 h 45 min at 1.25×)*

- **Do:** Give your agent working memory (the conversation) and long-term memory (a vector store); add a human-approval step before risky tool calls and retries with error recovery.

<a id="week-177"></a>

#### Week 177 · part 5 of 7 · §26

- [A Deep Dive on LLM Evaluation](https://www.youtube.com/watch?v=IsZVCnViwhk&t=1500s) — Hamel Husain · 24 min · watch 25:00 → 49:23
- [Prompt Injection, explained](https://www.youtube.com/watch?v=FgxwCaL6UTA) — Simon Willison · 12 min
- [Agentic AI Safety & Security by Dawn Song](https://www.youtube.com/watch?v=CvZDJxd4LKM) — UC Berkeley Agentic AI MOOC · 1 h 49 min

*2 h 26 min of video this week (≈ 1 h 56 min at 1.25×)*

- **Do:** Write an eval suite of 20 tasks (pass/fail checks plus an LLM judge); attack your agent with 5 prompt injections and add defences such as tool allow-lists and least-privilege permissions.

<a id="week-178"></a>

#### Week 178 · part 6 of 7 · §26 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 1 — personal research assistant (week 1 of 2): an agent that searches the web and your own PDFs (RAG), reads the sources and writes a cited summary.

<a id="week-179"></a>

#### Week 179 · part 7 of 7 · §26 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 1 — personal research assistant (week 2 of 2): add a planner that splits a question into sub-questions, memory of past questions, citation checks against the sources and an eval set; ship it as a CLI or Streamlit app.

### Frameworks & protocols: Transformers, LangChain, LangGraph, LlamaIndex, MCP, A2A, workflow engines — weeks 180–187 (§27)

- [LangGraph docs](https://langchain-ai.github.io/langgraph/)
- [LlamaIndex docs](https://docs.llamaindex.ai/)
- [Model Context Protocol](https://modelcontextprotocol.io/)
- [A2A protocol](https://github.com/a2aproject/A2A)
- [Temporal docs](https://docs.temporal.io/)

<a id="week-180"></a>

#### Week 180 · part 1 of 8 · §27

- [Getting Started With Hugging Face in 15 Minutes \| Transformers, Pipeline, Tokenizer, Models](https://www.youtube.com/watch?v=QEaBAZQCtwE) — AssemblyAI · 15 min
- [LangChain Crash Course for Beginners](https://www.youtube.com/watch?v=lG7Uxts9SXs) — freeCodeCamp.org · 1 h 6 min
- [LangGraph Complete Course for Beginners – Complex AI Agents with Python](https://www.youtube.com/watch?v=jGg_1h0qzaM) — freeCodeCamp.org · 1 h 16 min · watch 0:00 → 1:16:00

*2 h 36 min of video this week (≈ 2 h 5 min at 1.25×)*

- **Do:** Rebuild your research assistant in LangGraph: a state graph with tool nodes, a checkpointer and a human-in-the-loop interrupt; run a Transformers pipeline locally as one of its tools.

<a id="week-181"></a>

#### Week 181 · part 2 of 8 · §27

- [LangGraph Complete Course for Beginners – Complex AI Agents with Python](https://www.youtube.com/watch?v=jGg_1h0qzaM&t=4560s) — freeCodeCamp.org · 1 h 54 min · watch 1:16:00 → 3:09:52
- [Introduction to LlamaIndex with Python (2025)](https://www.youtube.com/watch?v=cCyYGYyCka4) — Alejandro AO · 40 min

*2 h 34 min of video this week (≈ 2 h 3 min at 1.25×)*

- **Do:** Index a document collection with LlamaIndex and compare its retrieval with your own RAG on 20 questions.

<a id="week-182"></a>

#### Week 182 · part 3 of 8 · §27

- [The Model Context Protocol (MCP)](https://www.youtube.com/watch?v=CQywdSdi5iA) — Anthropic · 20 min
- [Model Context Protocol (MCP) workshop](https://www.youtube.com/watch?v=kQmXtrmQ5Zg) — AI Engineer · 1 h 44 min
- [Introduction to Agent2Agent (A2A) Protocol](https://www.youtube.com/watch?v=Fbr_Solax1w) — Google Cloud Tech · 8 min

*2 h 12 min of video this week (≈ 1 h 45 min at 1.25×)*

- **Do:** Write an MCP server in Python that exposes two tools (search your notes, run SQL) and connect it to an MCP client or the MCP Inspector; read the A2A spec and write an agent card.

<a id="week-183"></a>

#### Week 183 · part 4 of 8 · §27

- [Running a High Throughput OpenAI-Compatible vLLM Inference Server on Modal](https://www.youtube.com/watch?v=QmY_7ePR1hM) — Modal · 45 min
- [AI and the Mechanics of Durable Execution](https://www.youtube.com/watch?v=89WOM-kV7Ws) — Temporal · 42 min
- [Agentic AI Frameworks/AutoGen & Multimodal Assistant](https://www.youtube.com/watch?v=OOdtmCMSOo4) — UC Berkeley LLM Agents MOOC · 1 h 5 min

*2 h 31 min of video this week (≈ 2 h 1 min at 1.25×)*

- **Do:** Point your agent at your own vLLM OpenAI-compatible endpoint; run a multi-step workflow with retries in Temporal; try a two-agent conversation with AutoGen.

<a id="week-184"></a>

#### Week 184 · part 5 of 8 · §27 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 2 — AI search & research engine (week 1 of 2): a Perplexity-style app: query → search API → fetch and clean pages → chunk and embed → retrieve → answer with inline citations.

<a id="week-185"></a>

#### Week 185 · part 6 of 8 · §27 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 2 — AI search & research engine (week 2 of 2): add re-ranking, follow-up questions, streamed answers and caching; measure citation accuracy on 30 questions.

<a id="week-186"></a>

#### Week 186 · part 7 of 8 · §27 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 3 — coding assistant on an open model (week 1 of 2): serve an open coding model (for example Qwen2.5-Coder or Devstral) with vLLM; build an agent with read-file, edit-file, run-tests and shell tools inside a Docker sandbox.

<a id="week-187"></a>

#### Week 187 · part 8 of 8 · §27 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 3 — coding assistant on an open model (week 2 of 2): expose the tools over MCP, add a plan → edit → test loop, and evaluate on 10 small bug-fix tasks from your own repositories.

### Advanced agents: multi-agent, hierarchical, research, coding, browser & computer use, observability, security — weeks 188–194 (§28)

- [Berkeley Advanced LLM Agents MOOC](https://llmagents-learning.org/sp25)
- [Langfuse docs](https://langfuse.com/docs)
- [E2B sandboxes](https://e2b.dev/docs)
- [browser-use](https://github.com/browser-use/browser-use)
- [pgvector](https://github.com/pgvector/pgvector)

<a id="week-188"></a>

#### Week 188 · part 1 of 7 · §28

- [Hierarchical multi-agent systems with LangGraph](https://www.youtube.com/watch?v=B_0TNuYi56w) — LangChain · 12 min
- [Multi-Agent Systems in Era of LLMs by Oriol Vinyals](https://www.youtube.com/watch?v=ntjOxjZMaac) — UC Berkeley Agentic AI MOOC · 59 min
- [AI Agents to Automate Science by James Zou](https://www.youtube.com/watch?v=yqPIsTTdUkc) — UC Berkeley Agentic AI MOOC · 1 h 1 min
- [Agents for Software Development by Graham Neubig](https://www.youtube.com/watch?v=f9L9Fkq-8K4) — UC Berkeley LLM Agents MOOC · 30 min · watch 0:00 → 30:00

*2 h 42 min of video this week (≈ 2 h 10 min at 1.25×)*

- **Do:** Build a hierarchical orchestrator–worker system in LangGraph: a planner sends sub-questions to researcher agents in parallel and a writer merges their findings.

<a id="week-189"></a>

#### Week 189 · part 2 of 7 · §28

- [Agents for Software Development by Graham Neubig](https://www.youtube.com/watch?v=f9L9Fkq-8K4&t=1800s) — UC Berkeley LLM Agents MOOC · 31 min · watch 30:00 → 1:00:42
- [Build a coding-agent harness from an empty loop — Tejas Kumar](https://www.youtube.com/watch?v=hUCn9ZnXujQ) — AI Engineer · 1 h 1 min
- [Multimodal Autonomous AI Agents by Ruslan Salakhutdinov](https://www.youtube.com/watch?v=RPINOYM12RU) — UC Berkeley Advanced LLM Agents MOOC · 1 h 18 min

*2 h 50 min of video this week (≈ 2 h 16 min at 1.25×)*

- **Do:** Give your coding agent a proper harness (context management, sub-agents, a test-driven stopping rule); automate a simple web task with a browser agent (Playwright or browser-use).

<a id="week-190"></a>

#### Week 190 · part 3 of 7 · §28

- [Building Computer Use Agents (CUA)](https://www.youtube.com/watch?v=zr_DuUzFEd4) — Microsoft Developer · 17 min
- [10 min Walkthrough of Langfuse – Open Source LLM Observability, Evaluation, and Prompt Management](https://www.youtube.com/watch?v=2E8iTvGo9Hs) — Langfuse · 10 min
- [Running AI Agents in Secure Sandboxes with E2B & Docker MCP \| Docker’s AI Guide to the Galaxy](https://www.youtube.com/watch?v=csT16BaTHwY) — Docker · 25 min
- [Why AI Agents Need Sandboxes for Security & Access Control](https://www.youtube.com/watch?v=iR4Cy-RURbo) — IBM Technology · 6 min
- [Anthropic workshop: build agents that run for hours](https://www.youtube.com/watch?v=mR-WAvEPRwE) — AI Engineer · 1 h 16 min

*2 h 14 min of video this week (≈ 1 h 47 min at 1.25×)*

- **Do:** Trace your agents with Langfuse; run tool code in a sandbox (Docker or E2B); turn one task into a long-running job with checkpoints, so it can resume after a crash; try a computer-use agent in a virtual machine.

<a id="week-191"></a>

#### Week 191 · part 4 of 7 · §28 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 4 — multi-agent research system (week 1 of 2): a planner, parallel researcher agents and a writer–critic pair with shared state and a token budget.

<a id="week-192"></a>

#### Week 192 · part 5 of 7 · §28 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 4 — multi-agent research system (week 2 of 2): add tracing, cost and latency dashboards, and guardrails against prompt injection from web pages; compare quality with a single agent on 20 questions.

<a id="week-193"></a>

#### Week 193 · part 6 of 7 · §28 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 5 — assistant with persistent, user-controlled memory (week 1 of 2): store memories in Postgres + pgvector with a clear schema; the user can view, edit, export and delete every memory.

<a id="week-194"></a>

#### Week 194 · part 7 of 7 · §28 · project week

No new videos: the whole week goes to the project.

- **Do:** Project 5 — assistant with persistent, user-controlled memory (week 2 of 2): add memory extraction and consolidation, retrieval at chat time, a consent prompt before saving anything sensitive, encryption at rest, and tests proving that deleted memories are never recalled.

## Reference resources

### Free textbooks

- [Mathematics for Machine Learning](https://mml-book.github.io/)
- [Linear Algebra Done Right (open access)](https://linear.axler.net/)
- [An Introduction to Statistical Learning](https://www.statlearning.com/)
- [Understanding Deep Learning (Simon Prince)](https://udlbook.github.io/udlbook/)
- [Dive into Deep Learning](https://d2l.ai/)
- [Deep Learning (Goodfellow, Bengio, Courville)](https://www.deeplearningbook.org/)
- [Reinforcement Learning: An Introduction (Sutton & Barto)](http://incompleteideas.net/book/the-book-2nd.html)
- [Speech and Language Processing (Jurafsky & Martin)](https://web.stanford.edu/~jurafsky/slp3/)
- [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/)
- [Convex Optimization (Boyd & Vandenberghe)](https://web.stanford.edu/~boyd/cvxbook/)

### Practice

- [Khan Academy maths](https://www.khanacademy.org/math)
- [Stat 110 problems](http://stat110.net)
- [NeetCode roadmap](https://neetcode.io/roadmap)
- [Kaggle Learn & competitions](https://www.kaggle.com/learn)
- [Stanford CS336 assignments](https://stanford-cs336.github.io/)
- [CS231n assignments](https://cs231n.github.io/)

### Free compute

- [Google Colab (free GPU)](https://colab.research.google.com/)
- [Kaggle notebooks (free GPUs, including 2×T4)](https://www.kaggle.com/code)
- [Hugging Face Spaces (host demos)](https://huggingface.co/spaces)

### Courses with free materials

- [Hugging Face LLM course](https://huggingface.co/learn/llm-course)
- [Hugging Face agents course](https://huggingface.co/learn/agents-course)
- [Hugging Face deep RL course](https://huggingface.co/learn/deep-rl-course)
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/course/2022/)
- [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp)

### Keep up with research

- [arXiv cs.LG (new papers)](https://arxiv.org/list/cs.LG/recent)
- [Hugging Face daily papers](https://huggingface.co/papers)
- [Lilian Weng’s blog](https://lilianweng.github.io/)
- [Sebastian Raschka — Ahead of AI](https://magazine.sebastianraschka.com/)
- [Distill (interactive ML articles)](https://distill.pub/)

---

Every video and book here is free. Alex Aiken’s compiler lectures and one Andrew Ng lecture are re-uploads by others; Andrew Ng’s Machine Learning Specialization videos carry generic titles on YouTube, so the plan names each lesson. Free Colab and Kaggle GPUs cover almost every exercise; a multi-node training run is easier with a few dollars of cloud credit.
