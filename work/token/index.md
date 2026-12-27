# The melting temperature of a next-token distribution

> Softmax sampling is the Boltzmann distribution, so a language model can melt. I found its melting temperature in closed form and tested it on 12 models.

October to December 2026. Section: AI, LLMs, and ML.

Paper: [The Melting Temperature of a Next-Token Distribution](https://doi.org/10.5281/zenodo.23219063)

## Results

- Predicted from the logit gap and log V alone, across a 976x range of vocabulary sizes
- 8 of my hypotheses died, and all 8 are published

## Story

Can the next token tell you how to sample an entire solution? I followed 6,200 short generations on 200 maths problems with Llama 3.2 1B. At sampling temperature 1.5, the typical melting temperature along sampled prefixes fell to 37% of the greedy value. At 0.7 it stayed near 98%. These comparisons cover the first 31 steps after the prompt and say nothing by themselves about correct answers.

## Links

- [Project](https://github.com/pragyaangaur/token-thermodynamics)

## See also

- [Viscous conservation laws](https://pragyaangaur.dev/work/viscous/index.md)
- [Magnetic limb-darkening audit](https://pragyaangaur.dev/work/limb-audit/index.md)
- [Cellblock](https://pragyaangaur.dev/work/cellblock/index.md)

By [Pragyaan Gaur](https://pragyaangaur.dev/). The full index is at https://pragyaangaur.dev/llms.txt and https://pragyaangaur.dev/index.json.
