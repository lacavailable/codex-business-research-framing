# OR Computational Contribution

Use this reference for formulations, algorithms, bounds, certificates, compilers, or solver results.

## Keep distinct

- **Equivalent formulation:** same feasible decisions and true optimum.
- **Formulation strength:** relaxation or bound quality, not a changed optimum.
- **Local hull:** convexification before additional global coupling.
- **Global ideality:** integrality after every supplied coupling constraint.
- **Coefficient compilation:** computation of coefficients for an unchanged master.
- **Cold compilation time:** coefficient/model construction including setup.
- **Master solve time:** optimization after construction.
- **Feasible incumbent:** executable solution, not necessarily optimal.
- **Optimality certificate:** proof relative to the model.
- **Benchmark observation:** measured behavior under supplied instances, hardware, solver, settings, and limits.
- **Development validation:** bounded checks of logic or implementation.
- **Operational value:** a model result connected through a decision process.
- **Realized value:** an empirical business or social outcome.

## Rules

1. Runtime, node count, root gap, model size, solved count, or certificate status is not profit, service, welfare, or adoption.
2. A stronger equivalent formulation does not change the true optimum.
3. A local hull does not imply global ideality after resource intersection.
4. A coefficient compiler is not a stronger formulation when the master is identical.
5. Cold compilation time is not master solve time.
6. One time limit is one case, not plural or general solved-count evidence.
7. A slower reported median cannot be described as a speedup.
8. Small synthetic development checks are not large-scale performance or external validation.
9. An incumbent must be separated from its quality and from proof of optimality.
10. A post-deadline certificate cannot improve the completed decision.
11. Any computational value claim needs an explicit operational pathway.
12. Generalization beyond tested conditions remains conditional or not supplied.

When reporting results, state the supplied instance family, scale, hardware, solver/version, settings, time limit, comparator, repetitions or variability, and whether the result concerns bounds, incumbents, certificates, compilation, solve time, or total time. Never invent missing benchmark conditions.
