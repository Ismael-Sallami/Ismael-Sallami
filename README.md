<a href="https://ismael-sallami.github.io/Ismael-Sallami/"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="./hero/dark.svg">
  <img src="./hero/light.svg" width="100%" alt="Ismael Sallami Moreno. Two degrees, one habit: finding the best trade-off. On the right, a cloud of portfolios evolves until it settles on the efficient frontier between risk and return.">
</picture></a>

I'm in the final year of a double degree in **Computer Science** and **Business Administration** at the University of Granada, Spain. One half taught me to make things fast. The other half keeps asking what they cost.

**[Portfolio](https://ismael-sallami.github.io)** · **[LinkedIn](https://www.linkedin.com/in/ismael-sallami-moreno-2257072b9)** · **[Email](mailto:ismengineer23@gmail.com)** · **[Notes for my classmates](https://elblogdeismael.github.io)** (in Spanish)

## You have €100. Can you beat my algorithm?

<a href="https://ismael-sallami.github.io/Ismael-Sallami/"><picture><source media="(prefers-color-scheme: dark)" srcset="./hero/cards/play-dark.svg"><img src="./hero/cards/play-light.svg" width="100%" alt="Play: ten coins, eight made-up companies, one algorithm to beat."></picture></a>

Give ten coins to eight companies that don't exist and try to earn a lot without depending on luck. **[Play in your browser](https://ismael-sallami.github.io/Ismael-Sallami/)**, no account needed. The red dots in the header are a genetic algorithm solving the same puzzle, and the best players go up there with it. The market changes every Monday.

<!-- ranking -->
| | Player | Portfolio | Score |
|--:|:--|:--|--:|
| 1 | [Ismael-Sallami](https://github.com/Ismael-Sallami) | `A40 B20 D10 E10 F20` | 93.5% |
<!-- /ranking -->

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
