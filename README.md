<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./hero/dark.svg">
  <img src="./hero/light.svg" width="100%" alt="Ismael Sallami Moreno. Two degrees, one habit: finding the best trade-off. On the right, a cloud of portfolios evolves until it settles on the efficient frontier between risk and return.">
</picture>

I'm in the final year of a double degree in **Computer Science** and **Business Administration** at the University of Granada, Spain. One half taught me to make things fast. The other half keeps asking what they cost.

**[Portfolio](https://ismael-sallami.github.io)** · **[LinkedIn](https://www.linkedin.com/in/ismael-sallami-moreno-2257072b9)** · **[Email](mailto:ismengineer23@gmail.com)** · **[Notes for my classmates](https://elblogdeismael.github.io)** (in Spanish)

## Can you beat the chart?

The chart up there is a real run of NSGA-II, the kind of genetic algorithm I use in my thesis. Each red dot is a way to split your money between eight companies that don't exist, and the dots spent 90 generations looking for the best return at every level of risk.

Your turn. Split your money, and your dot goes on the chart with your name on it.

### [Play: open an issue with your portfolio](https://github.com/Ismael-Sallami/Ismael-Sallami/issues/new?title=play%20A40%20C30%20G30&body=Edit%20the%20title%2C%20then%20press%20Create.%20Each%20letter%20is%20a%20company%20and%20the%20number%20is%20how%20much%20goes%20there.)

The title is your move: `play A40 C30 G30` puts 40 in A, 30 in C and 30 in G. You score by return per unit of risk, and 100% is the best the algorithm found. It can be beaten.

<table><tr><td valign="top">

**This week's market**

<!-- market -->
| | Company | Return | Risk |
|:--|:--|--:|--:|
| **A** | Alhambra Tiles | 0.3% | 5.3% |
| **B** | Broadband Goats | 2.8% | 9.4% |
| **C** | Churros Overnight | 1.8% | 12.1% |
| **D** | Darro Submarines | 5.7% | 17.1% |
| **E** | Elvira Umbrellas | 9.1% | 17.9% |
| **F** | Flamenco Cloud | 11.7% | 23.7% |
| **G** | Granada Fruit | 11.2% | 27.4% |
| **H** | Haunted Hostels | 9.6% | 29.3% |
<!-- /market -->

</td><td valign="top">

**Best players**

<!-- ranking -->
| | Player | Portfolio | Score |
|--:|:--|:--|--:|
| 1 | [Ismael-Sallami](https://github.com/Ismael-Sallami) | `D20 E35 F25 G10 H10` | 98.4% |
<!-- /ranking -->

</td></tr></table>

<details>
<summary>A hint, and the rules</summary>
<br>

Companies that don't move together cancel out part of each other's risk, so the best single company is not the best answer. The market changes every Monday and the ranking starts again. A script reads your title, answers in the issue and closes it: [this one](./hero/hero.py), about 300 lines of plain Python. No real money, companies or advice involved.

</details>

## Right now

- **Thesis, Computer Science.** Tuning vLLM with multi-objective evolutionary search, so a language model spends less energy per token without making people wait. Measured on an NVIDIA B200.
- **Open source.** Still sending patches to [Mifos Gazelle](https://github.com/openMF/mifos-gazelle) after Google Summer of Code, and starting with GPU cost metrics in [OpenCost](https://github.com/opencost/opencost).

## Things I built

Every one of them started as two things I wanted at the same time.

<a href="https://github.com/Ismael-Sallami/metaheuristics"><picture><source media="(prefers-color-scheme: dark)" srcset="./hero/cards/metaheuristics-dark.svg"><img src="./hero/cards/metaheuristics-light.svg" width="415" alt="metaheuristics. Better answer, same budget. 15 algorithms from scratch, 17,000 runs. C++."></picture></a>
<a href="https://github.com/Ismael-Sallami/personal-finance-manager"><picture><source media="(prefers-color-scheme: dark)" srcset="./hero/cards/finance-dark.svg"><img src="./hero/cards/finance-light.svg" width="415" alt="personal-finance-manager. Know your money, keep your data. Self-hosted, with a Telegram bot. Python."></picture></a>
<a href="https://github.com/Ismael-Sallami/parchis-ai"><picture><source media="(prefers-color-scheme: dark)" srcset="./hero/cards/parchis-dark.svg"><img src="./hero/cards/parchis-light.svg" width="415" alt="parchis-ai. Look further, answer in time. Alpha-beta to depth 8, with pruning. C++."></picture></a>
<a href="https://github.com/Ismael-Sallami/agent-desktop-linux-cursor"><picture><source media="(prefers-color-scheme: dark)" srcset="./hero/cards/desktop-dark.svg"><img src="./hero/cards/desktop-light.svg" width="415" alt="agent-desktop-linux-cursor. Lend your PC, keep your mouse. A private desktop for AI agents. Python."></picture></a>
<a href="https://github.com/Ismael-Sallami/md2html"><picture><source media="(prefers-color-scheme: dark)" srcset="./hero/cards/quiz-dark.svg"><img src="./hero/cards/quiz-light.svg" width="415" alt="md2html. Quizzes that mark themselves. One HTML file, no server. JavaScript."></picture></a>
<a href="https://github.com/Ismael-Sallami/algorithms-and-patterns"><picture><source media="(prefers-color-scheme: dark)" srcset="./hero/cards/sorting-dark.svg"><img src="./hero/cards/sorting-light.svg" width="415" alt="algorithms-and-patterns. Learn it once, find it again. Almost 200 implementations. C++."></picture></a>

Some problems don't let you negotiate. For those, there is [a formal proof that 3-Partition is strongly NP-complete](https://github.com/Ismael-Sallami/3-Partition-NP-Completeness).

## Google Summer of Code 2026

I spent the summer with [The Mifos Initiative](https://mifos.org), adding OpenSPP, a social protection platform, to the tool that deploys their open source banking stack on Kubernetes. A subsidy now travels the whole way, from a household in a registry to money in an account:

```mermaid
flowchart LR
    A["OpenSPP<br/>who gets paid"] --> B["Payment Hub EE<br/>orchestration"] --> C["Mojaloop<br/>transfer"] --> D["Apache Fineract<br/>bank account"]
```

- **20 pull requests merged** during the programme, with a Helm chart written from scratch.
- **Around 60 pods on a single 16 GB node.** It ran out of CPU reservations long before it ran out of memory.
- **The bug I learned most from** didn't crash. Transfers were marked `COMPLETED` while no money had moved, and only the ledger's audit trail gave it away. Since then I go to the ledger first.

[Final report](https://gist.github.com/Ismael-Sallami/68d4d36489500cfb36c420e6c58003e9) · [Project page](https://summerofcode.withgoogle.com/programs/2026/projects/RppPk6jU) · [All my pull requests](https://github.com/openMF/mifos-gazelle/pulls?q=is%3Apr+author%3AIsmael-Sallami+is%3Amerged)

## Toolbox

**Languages** &nbsp; C++, Python, SQL, Bash, Java, JavaScript<br>
**Systems** &nbsp; Linux, Docker, Kubernetes, Helm, Ansible, Prometheus, Grafana<br>
**Data and optimisation** &nbsp; scikit-learn, Keras, pandas, statsmodels, evolutionary algorithms<br>
**Business** &nbsp; accounting, econometrics, financial analysis<br>
**Spoken** &nbsp; Spanish (native), English (C1, Trinity ISE III)

<sub>Based in Granada. If you are weighing two things against each other, [write to me](mailto:ismengineer23@gmail.com).</sub>
