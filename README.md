<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./hero/dark.svg">
  <img src="./hero/light.svg" width="100%" alt="Ismael Sallami Moreno. Two degrees, one habit: finding the best trade-off. On the right, a cloud of portfolios evolves until it settles on the efficient frontier between risk and return.">
</picture>

I'm in the final year of a double degree in **Computer Science** and **Business Administration** at the University of Granada, Spain. One half taught me to make things fast. The other half keeps asking what they cost.

The chart above is a real run of NSGA-II, a genetic algorithm, looking for the best return at every level of risk in a made-up market. It is [a couple of hundred lines of plain Python](./hero/hero.py), and every Monday it gets a new market to solve.

**[Portfolio](https://ismael-sallami.github.io)** · **[LinkedIn](https://www.linkedin.com/in/ismael-sallami-moreno-2257072b9)** · **[Email](mailto:ismengineer23@gmail.com)** · **[Notes for my classmates](https://elblogdeismael.github.io)** (in Spanish)

## Right now

- **Thesis, Computer Science.** Tuning vLLM with multi-objective evolutionary search, so a language model spends less energy per token without making people wait. Measured on an NVIDIA B200.
- **Open source.** Still sending patches to [Mifos Gazelle](https://github.com/openMF/mifos-gazelle) after Google Summer of Code, and starting with GPU cost metrics in [OpenCost](https://github.com/opencost/opencost).

## Things I built, and what each one had to balance

| Project | Pulling one way | Pulling the other | Where it landed |
|:--|:--|:--|:--|
| **[metaheuristics](https://github.com/Ismael-Sallami/metaheuristics)**<br><sub>C++</sub> | A better solution | A fixed budget of evaluations | 15 algorithms written from scratch. In the last practice, about 17,000 runs, and a hybrid that cut the error by 7 to 8 orders of magnitude on the F1 function |
| **[personal-finance-manager](https://github.com/Ismael-Sallami/personal-finance-manager)**<br><sub>Python · FastAPI · Postgres</sub> | Knowing where the money goes | Giving your bank data to someone else | A self-hosted app with a Telegram bot and read-only bank sync. I use it for my own accounts |
| **[parchis-ai](https://github.com/Ismael-Sallami/parchis-ai)**<br><sub>C++</sub> | Seeing further ahead | Time to move | Alpha-beta to depth 8, with quiescence search so it doesn't stop looking mid-capture |
| **[agent-desktop-linux-cursor](https://github.com/Ismael-Sallami/agent-desktop-linux-cursor)**<br><sub>Python · X11</sub> | An AI agent that can use real apps | Keeping your own mouse | The agent gets a private desktop with its own cursor, and you keep working on yours |
| **[md2html](https://github.com/Ismael-Sallami/md2html)**<br><sub>JavaScript · Python</sub> | Quizzes that mark themselves | No server, no account | Markdown in, one HTML file out, and it runs offline |
| **[algorithms-and-patterns](https://github.com/Ismael-Sallami/algorithms-and-patterns)**<br><sub>C++</sub> | Remembering everything | Finding it again | Almost 200 implementations sorted by pattern, compiled and run on every push |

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
