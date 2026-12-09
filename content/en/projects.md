---
title: "Portfolio & resources"
description: "Projects by Yacine Bekka: a framework for deployment-side evals of LLM systems, a Yahtzee agent with its report, an option pricer and a proxy server."
---

## Projects

**Which Factor of a Compound LLM System Matters? Deployment-Side Evals with a Judge and a Human Audit**

A framework to find which factor of a compound LLM system, such as the model, the prompt or the retriever, changes the quality of the output. An LLM judge scores every configuration, raters score a random audit of the tasks, and the Factor Table reports each main effect and interaction with the judge's bias.

- **Status:** preprint, not peer reviewed. Sole author.
- **Method:** Prediction-Powered Inference with classical factorial ANOVA, with the task as the statistical unit. The estimator is classical. The paper adapts it to factorial grids and to planning a study.
- **Evidence:** two public benchmarks with human ratings, Attributed QA and a news summarization grid. Not a production system.
- **AI assistant:** an AI assistant was used in preparing the paper, and the paper says so.

[Preprint](https://zenodo.org/records/24869690) · [Code](https://github.com/yacinebekka/deployment-side-evals) · [Data](https://github.com/yacinebekka/ppi-datasets)

**Yahtzee agent.** A Monte Carlo Tree Search agent that plays Yahtzee, fully in the browser. Adversary and assistant modes. The technical report models the game as a Markov decision process and tests two settings of the agent with a factorial experiment and a power analysis.

[Play](https://yacinebekka.github.io/YathzeeMCTSAgent/) · [Report](../TR%20-%20Yahtzee%20MCTS.html) · [Code (JS)](https://github.com/yacinebekka/YathzeeMCTSAgent)

**Option pricer.** A CRR binomial tree pricing engine for European and American options (calls and puts) on stocks, indices, currencies and futures. An interactive web version runs entirely in the browser, with reference tests against Hull and Black-Scholes.

[Online pricer](../option-pricer/) · [Code (Python)](https://github.com/yacinebekka/option-pricer)

**TS Proxy.** An HTTP/HTTPS/SOCKS5 proxy server with extra features: allow and block lists, and basic DDoS countermeasures.

[Source code](https://github.com/yacinebekka/ts_proxy)

## Resources & code

- [deployment-side-evals](https://github.com/yacinebekka/deployment-side-evals): the Factor Table library and the simulation checks of the paper (Python)
- [ppi-datasets](https://github.com/yacinebekka/ppi-datasets): the benchmark data used in the paper
- [YathzeeMCTSAgent](https://github.com/yacinebekka/YathzeeMCTSAgent): the agent and the web app (JavaScript)
- [yahtzee_mdp](https://github.com/yacinebekka/yahtzee_mdp): engine and MCTS for research (Python)
- [option-pricer](https://github.com/yacinebekka/option-pricer): binomial pricing engine (Python)
- [statistics](https://github.com/yacinebekka/statistics): homemade statistical test library
- [ts_proxy](https://github.com/yacinebekka/ts_proxy): HTTP/HTTPS/SOCKS5 proxy
- [Technical report: Yahtzee MCTS](../TR%20-%20Yahtzee%20MCTS.html)
