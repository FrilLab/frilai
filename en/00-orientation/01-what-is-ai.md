# What is artificial intelligence?

[한국어](../../ko/00-orientation/01-what-is-ai.md) · **English**

[Part index](README.md) · [Next: 00-02 How does a machine learn? →](02-how-machines-learn.md)

## Learning objectives

After this chapter you will be able to:
- explain how artificial intelligence, machine learning and deep learning relate to each other;
- decide whether a described program learns, by naming its task, experience and performance measure;
- put the main events of this chapter's short history in order;
- name, with a date, things that current general-purpose AI systems do well and poorly, and plan how to check their output.

## Prerequisites

- none

## Motivation and intuition

A program that filters spam, a program that plays chess and a chatbot are all called "AI". They work in very different ways. If one word covers all of them, it is hard to say what a particular system can do, or why it fails.

This chapter gives you three nested words, a short history that shows where they come from, and a dated picture of what today's systems do. You do not need programming or mathematics.

## Key terms

- artificial intelligence (AI)
- machine learning (ML)
- deep learning (DL)
- AI system
- model
- training
- neural network (NN)
- general-purpose AI
- hallucination
- benchmark
- knowledge base
- logistic regression
- perceptron
- back-propagation
- Transformer
- attention
- graphics processing unit (GPU)

## Concepts and definitions

### Artificial intelligence

> **Simplification:** In this book, **artificial intelligence (AI)** is the field that studies and builds machines that carry out tasks we associate with intelligence, such as understanding language, recognizing images or making decisions. This working definition does not settle what "intelligence" is, and it does not draw a sharp border between AI and other software. Other documents draw that border in their own words.

A proposal written in 1955 for a summer research project at Dartmouth College used the name "artificial intelligence". Its starting conjecture was that every aspect of learning, or any other feature of intelligence, can in principle be described so precisely that a machine can be made to simulate it (McCarthy et al., 2006). This was a conjecture to be tested, not a result.

It helps to separate the field from the things it builds.

> **Definition: AI system**
> The AI Risk Management Framework of the US National Institute of Standards and Technology (NIST) uses this term for an engineered or machine-based system that can, for a given set of objectives, generate outputs such as predictions, recommendations or decisions that influence real or virtual environments. AI systems are designed to operate with varying levels of autonomy (Tabassi, 2023).

This definition describes what goes in and out. It does not say that the system must learn.

### Machine learning

Some tasks can be written down as exact rules. Chess is one: a short list of formal rules describes the board and the legal moves, and IBM's Deep Blue system defeated the world champion Garry Kasparov in 1997. Many everyday tasks, such as recognizing objects or speech, are much harder to describe with rules. Projects that tried to type knowledge about the world into computers by hand did not achieve a major success (Goodfellow et al., 2016).

**Machine learning (ML)** takes another route: the computer gets its behavior from data.

> **Definition: machine learning**
> A computer program is said to learn from experience E with respect to some class of tasks T and performance measure P, if its performance at tasks in T, as measured by P, improves with experience E (Mitchell, 1997).

For a spam filter:

| Part | Meaning | Spam filter |
|---|---|---|
| Task T | What the program must do | Mark each message as spam or not spam |
| Experience E | What it learns from | Past messages that people have already marked |
| Performance P | How you measure it | Share of new messages marked correctly |

The thing that turns an input into an output is called a **model**. Adjusting a model using data is called **training**. Chapter 00-02 carries out this process with numbers you can check by hand.

### Deep learning

A **neural network (NN)** is a model built from many simple computing units that are connected to each other. The units were loosely inspired by the brain, but these networks are generally not designed to be realistic models of it (Goodfellow et al., 2016).

> **Definition: deep learning**
> **Deep learning (DL)** is a kind of machine learning that represents the world as a nested hierarchy of concepts: complex concepts are built from simpler ones, and more abstract representations are computed from less abstract ones (Goodfellow et al., 2016).

> **Simplification:** For now, read DL as "machine learning with neural networks that have many layers". This leaves out how to count layers (there is no single correct way) and what each layer computes. Neural networks are covered in chapter 06-01.

For an image, you can picture early steps responding to edges, later steps to corners and then object parts, and the last steps to whole objects (Goodfellow et al., 2016). This picture is an intuition: what a given network actually computes has to be examined case by case.

The three words are nested. Deep learning is one kind of machine learning, and machine learning is one approach to AI:

| Term | Contains | Example that is not in the next, narrower row |
|---|---|---|
| Artificial intelligence | All approaches, including hand-written rules | A system that reasons over a hand-written knowledge base |
| Machine learning | Approaches that learn from data | Logistic regression, a simple method covered in Part 05 |
| Deep learning | Learning with many layers of representation | A network with many layers |

So "all deep learning is machine learning" is true, but "all AI is machine learning" is not.

### A brief history

| Year | Event | Source |
|---|---|---|
| 1950 | Alan Turing replaces the question "Can machines think?" with a test based on an "imitation game": can a questioner tell a machine from a person through written answers? | Turing (1950) |
| 1955 | The Dartmouth proposal names "artificial intelligence" and plans a study for the summer of 1956. | McCarthy et al. (2006) |
| 1958 | Rosenblatt's perceptron is an early model that trains a single artificial neuron. | Goodfellow et al. (2016) |
| 1986 | Work by Rumelhart and colleagues applies back-propagation, a method used in training, to neural networks. | Goodfellow et al. (2016) |
| mid-1990s | Interest in neural networks declines after unrealistic promises and because other ML methods advance. | Goodfellow et al. (2016) |
| 1997 | Deep Blue defeats the world chess champion. | Goodfellow et al. (2016) |
| 2006 | A new wave of neural network research begins, under the name "deep learning". | Goodfellow et al. (2016) |
| 2012 | A deep neural network trained on graphics processing units (GPUs) wins an image recognition contest. Its authors report a top-5 error rate of 15.3%, against 26.2% for the second-best entry. ("Top-5 error" counts a miss when the correct label is not among the five guesses.) | Krizhevsky et al. (2012) |
| 2017 | The Transformer, a network architecture based on a mechanism called attention, is published for machine translation. | Vaswani et al. (2017) |

Two lessons are useful. Progress was not a straight line. And neural networks are older than the recent excitement about them: research on them has had several waves (Goodfellow et al., 2016). This table is a small selection, not a complete history.

### What today's AI systems can and cannot do

This part is **as of February 2026**, the date of the International AI Safety Report 2026 (Bengio et al., 2026). Capabilities change quickly, so check the date before you rely on it.

The report studies **general-purpose AI**: models and systems that can perform a wide variety of tasks, not only one. A **benchmark** is a fixed set of test tasks used to compare systems.

| The report says current systems can | The report says they still have trouble with |
|---|---|
| Converse fluently in many languages | Producing text without false statements, called **hallucinations**, with very high reliability |
| Write code for narrow, well-defined software tasks | Carrying out multi-day projects on their own |
| Create realistic images and short videos | Useful physical tasks with robots, such as housework |
| Solve well-posed mathematics and science problems at graduate level | Problems that need new insight or heavy step-by-step combination |
| Help with parts of scientific research, such as literature reviews and data analysis | Performing as well in languages with much less digital text than English |

The report calls this profile "jagged": a system can do very well on a hard task and fail at one that looks easy. It also describes an "evaluation gap": results on tests do not reliably show how a system performs in real use. For Korean readers, the point about languages matters: a result measured in English does not by itself tell you the result in Korean. Measure in the language you will use.

What this means for you: fluent output is not evidence that the output is correct. Check factual claims against sources, run code and read it, and test a system on your own examples before you depend on it.

## Common mistakes

| Symptom | Cause | Fix |
|---|---|---|
| Using "AI", "machine learning" and "deep learning" as the same word | The words are nested, not equal | Ask: is it learned from data? Does it use many layers? |
| Trusting an answer because it reads well | Fluency and correctness are different things | Check the claim against a source |
| Assuming a system that solves hard problems also solves easy ones | Capabilities are jagged | Test the exact task you care about |
| Quoting what AI "cannot do" without a date | Capabilities change | Write the date and the source |

## Summary

- AI is the field; an AI system is something built that produces outputs for given objectives.
- ML is an approach to AI in which performance at a task improves with experience.
- DL is a kind of ML that builds layered representations, usually with neural networks.
- Progress was not one steady rise; neural network research has had several waves.
- As of February 2026, general-purpose AI is strong on many well-scoped tasks, but it can state falsehoods and its abilities are uneven.

## Exercises

1. ★ Put these from widest to narrowest: machine learning, artificial intelligence, deep learning. Give one example that belongs to the widest group only.
2. ★★ Program A marks a message as spam if it contains a word from a list that a person wrote; the list never changes. Program B changes the weight it gives to each word using messages that people marked, and its share of correct answers on new messages rises as it sees more of them. Which program learns, according to the definition of Mitchell (1997)? For that program, name T, E and P.
3. ★ Order these events: Deep Blue defeats the world champion; the Dartmouth proposal; the start of the "deep learning" wave; Turing's imitation game; the publication of the Transformer.
4. ★★★ A friend wants to use a chatbot to summarize Korean rental contracts. Using this chapter, list two risks and describe a small test to run before relying on it.

## Solutions

<details>
<summary>Solution 1</summary>

Artificial intelligence, then machine learning, then deep learning. An example of AI that is not machine learning is a system that draws conclusions from hand-written rules and facts.

</details>

<details>
<summary>Solution 2</summary>

Program B learns. T: marking new messages as spam or not spam. E: the messages that people marked. P: the share of new messages marked correctly. Program A may be useful, but its performance does not improve with experience, so it does not learn under this definition.

</details>

<details>
<summary>Solution 3</summary>

1. Turing's imitation game (1950)
2. The Dartmouth proposal (1955)
3. Deep Blue defeats the world champion (1997)
4. The start of the "deep learning" wave (2006)
5. The publication of the Transformer (2017)

</details>

<details>
<summary>Solution 4</summary>

Example answer. Risks: the summary may state something that is not in the contract (hallucination); results may be weaker in Korean than results reported for English. Test: take a few contracts with personal details removed, or made-up ones, write down beforehand the facts a summary must contain (amounts, dates, duties), and compare each summary with that list and with the original text. Count missing and invented items. A small test can reveal problems, but passing it does not prove the tool is safe, and it does not replace reading the contract.

Do not paste real contracts with personal data into a tool that you are not allowed to use for them.

</details>

## References

- Bengio, Y. (Chair), et al. (2026). *International AI Safety Report 2026*. Research series number DSIT 2026/001. https://internationalaisafetyreport.org/sites/default/files/2026-02/international-ai-safety-report-2026.pdf (accessed 2026-12-22; [archived snapshot](https://web.archive.org/web/20261214225445/https://internationalaisafetyreport.org/sites/default/files/2026-02/international-ai-safety-report-2026.pdf))
  - Supports: reported capabilities and limitations of general-purpose AI, "jagged" capabilities and the "evaluation gap" (§1.2, Key information, p. 26, and Table 1.4, p. 27); hallucinations (p. 29); uneven performance across languages (§1.2, p. 30).
  - Verified: 2026-12-22, drafting AI agent, against the report PDF.
- Goodfellow, I., Bengio, Y., & Courville, A. (2016). *Deep Learning*. MIT Press. https://www.deeplearningbook.org/contents/intro.html (accessed 2026-12-22; [archived snapshot](https://web.archive.org/web/20261219123925/https://www.deeplearningbook.org/contents/intro.html))
  - Supports: formal-rule tasks, Deep Blue and hand-coded knowledge bases (Ch. 1, p. 2); nesting of deep learning in machine learning and AI (p. 8 and Figure 1.4, p. 9); logistic regression and spam filtering as machine learning (p. 3); layered features from edges to object parts (pp. 5–6 and Figure 1.2); waves of neural network research, perceptron and biological inspiration (§1.2.1, p. 13 and Figure 1.7); back-propagation, the mid-1990s decline and the wave from 2006 (§1.2.1, pp. 17–18).
  - Verified: 2026-12-22, drafting AI agent, against the authors' online edition.
- Krizhevsky, A., Sutskever, I., & Hinton, G. E. (2012). ImageNet classification with deep convolutional neural networks. *Advances in Neural Information Processing Systems 25*. https://proceedings.neurips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf
  - Supports: GPU training of a deep network and the reported ILSVRC-2012 top-5 error rates (Abstract, p. 1; Table 2).
  - Verified: 2026-12-22, drafting AI agent, against the proceedings PDF.
- McCarthy, J., Minsky, M. L., Rochester, N., & Shannon, C. E. (2006). A proposal for the Dartmouth summer research project on artificial intelligence, August 31, 1955. *AI Magazine, 27*(4), 12–14. https://doi.org/10.1609/aimag.v27i4.1904 · https://ojs.aaai.org/aimagazine/index.php/aimagazine/article/view/1904
  - Supports: the name, the planned summer 1956 study and the conjecture (p. 12).
  - Verified: 2026-12-22, drafting AI agent, against the publisher PDF, retrieved from the open-access article page.
- Mitchell, T. M. (1997). *Machine Learning*. McGraw-Hill. https://www.cs.cmu.edu/~tom/files/MachineLearningTomMitchell.pdf (accessed 2026-12-22; [archived snapshot](https://web.archive.org/web/20261206080547/https://www.cs.cmu.edu/~tom/files/MachineLearningTomMitchell.pdf))
  - Supports: definition of learning from experience (§1.1, p. 2).
  - Verified: 2026-12-22, drafting AI agent, against the copy on the author's site.
- Tabassi, E. (2023). *Artificial Intelligence Risk Management Framework (AI RMF 1.0)* (NIST AI 100-1). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.AI.100-1
  - Supports: definition of an AI system (p. 1).
  - Verified: 2026-12-22, drafting AI agent, against the NIST PDF and DOI record.
- Turing, A. M. (1950). Computing machinery and intelligence. *Mind, LIX*(236), 433–460. https://doi.org/10.1093/mind/LIX.236.433 · [Internet Archive scan of the October 1950 issue](https://archive.org/details/sim_mind_1950-10_59_236) (accessed 2026-12-22)
  - Supports: replacing "Can machines think?" with the imitation game (§1, pp. 433–434).
  - Verified: 2026-12-22, drafting AI agent, against the Internet Archive scan of *Mind* Vol. 59, No. 236 (pp. 433–434); metadata against the DOI record.
- Vaswani, A., Shazeer, N., Parmar, N., et al. (2017). Attention is all you need. *Advances in Neural Information Processing Systems 30*. arXiv:1706.03762v7. https://proceedings.neurips.cc/paper_files/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html · https://arxiv.org/abs/1706.03762v7
  - Supports: the Transformer, based on attention, evaluated on machine translation (Abstract).
  - Verified: 2026-12-22, drafting AI agent, against arXiv v7 and the NeurIPS proceedings PDF.

## Related chapters

- 00-02 How does a machine learn?
- 00-04 The AI landscape

[Part index](README.md) · [Next: 00-02 How does a machine learn? →](02-how-machines-learn.md)
