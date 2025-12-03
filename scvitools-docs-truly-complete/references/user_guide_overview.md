# Scvitools-Docs-Truly-Complete - User Guide Overview

**Pages:** 5

---

## Variational Inference — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/background/variational_inference.html

**Contents:**
- Variational Inference
- Contents
- Variational Inference#
- Approximating the posterior#
- End to end learning#
- Amortizing inference#

Suppose we have data \(x\) that we assume are generated via latent variables \(z\). In the case of a simplified scvi.model.SCVI, the data would be gene expression counts and the latent variable would be the low-dimensional representation that corresponds to cellular state.

For many interesting models, including all the models in this package, the posterior distribution of \(z\)

is intractable because the denominator, which is defined via integral cannot be computed analytically:

With variational inference [1], we cast the problem of finding the posterior distribution into an optimization problem by minimizing the KL divergence between an approximate posterior distribution \(q\) that belongs to some family of approximate densities \(Q\) and the true posterior. As an example, if \(Q\) is the family of multivariate Gaussians, then we would like to find the a mean and covariance matrix that best approximate the true posterior.

Abstraction of the variational inference problem. We seek to find an approximate posterior distribution that minimizes the KL divergence. Figure credit: Jeffrey Regier.#

Using Bayes Rule, we may rewrite this problem into something we can actually compute.

Manipulation of the last line allows us to rewrite the optimization problem as

where the first term is often called the “reconstruction error” and the second term as the KL divergence or “regularizer”. Presenting the problem this way reveals that the approximate posterior should provide samples that results in high probability of the data (reconstruction) while also being “close” to the prior \(p(z)\) (KL divergence).

So far we have an optimization problem that enables us to learn an approximation of the true posterior. It is often also the case that we have model parameters \(\theta\), which may be unknown, such that we can write the probability of the data as \(p_\theta(x)\). In the case of scVI, \(\theta\) would include the parameters of the decoder neural networks.

In addition to the model parameters \(\theta\), let \(\phi\) be the parameters of the approximate posterior (e.g., mean and covariance matrix if \(Q\) is the family of multivariate Gaussians). Using the derivation above, we can express the log probability of the data as

where the Evidence Lower Bound is the quantity we derived previously:

This quantity is aptly named as it lower bounds the log probability of the data, or the evidence due to the fact that the KL divergence is non-negative by definition:

It turns out that we can maximize the ELBO with respect to both the model parameters \(\theta\) and the variational parameters \(\phi\), which gives us both estimates of \(\theta\) and an approximate posterior on the latent variables. This can also be stated as minimizing our original KL divergence \(\mathrm{KL}(\,q_\phi(z)\, \| \,p_\theta(z \mid x)\,)\), but with a true posterior that is a moving target (as it is a function of \(\theta\)).

Let’s think about our high-dimensional single-cell data. If we have a model where we want to learn a posterior for a low-dimensional latent variable \(z\), then there will be an approximate posterior mean and variance parameter associated with each single cell. This scales linearly with the number of cells in our dataset.

To amortize the cost of inference, we can tie together all cells using a neural network. Now suppose that we feed each cell’s gene expression \(x\) through a neural network that outputs the mean and variance of \(q(z)\) for that cell. Inference will tend to be more scalable as the variational parameters are global (shared by all cells). On the other hand, we may pay a cost called the amortization gap [2] for this sharing.

Overall, this technique is typically called amortized variational inference and in some cases auto-encoding variational bayes [3].

Blei, David M., Alp Kucukelbir, and Jon D. McAuliffe (2017), Variational inference: A review for statisticians., Journal of the American statistical Association.

Cremer, Chris, Xuechen Li, and David Duvenaud. Inference suboptimality in variational autoencoders. International Conference on Machine Learning. PMLR, 2018.

Kingma, Diederik P., and Max Welling (2019), An introduction to variational autoencoders., arXiv preprint arXiv:1906.02691.

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
scvi.model.SCVI
```

---

## Differential Expression — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/background/differential_expression.html

**Contents:**
- Differential Expression
- Contents
- Differential Expression#
- Problem statement#
- Motivation#
- Notations and model assumptions#
- Approximating population-specific normalized expression levels#
- Detecting biologically relevant features#
- Providing easy-to-interpret predictions#

This page is under construction.

Differential expression analyses aim to quantify and detect expression differences of some quantity between conditions, e.g., cell types. In single-cell experiments, such quantity can correspond to transcripts, protein expression, or chromatin accessibility. A central notion when comparing expression levels of two cell states is the log fold-change

where \(\log h_{g}^A, \log h_{g}^B\) respectively denote the mean expression levels in subpopulations \(A\) and \(B\).

In the particular case of single-cell RNA-seq data, existing differential expression models often model that the mean expression level \(\log h_{g}^C\). as a linear function of the cell-state and batch assignments. These models face two notable limitations to detect differences in expression between cell-states in large-scale scRNA-seq datasets. First, such linear assumptions may not capture complex batch effects existing in such datasets accurately. When comparing two given states \(A\) and \(B\) in a large dataset, these models may also struggle to leverage data of a related state present in the data.

Deep generative models may not suffer from these problems. Most scvi-tools models use complex nonlinear mappings to capture batch effects on expression. Using amortization, they can leverage large amounts of data to better capture shared correlations between features. Consequently, deep generative models have appealing properties for differential expression in large-scale data.

This guide has two objectives. First, it aims to provide insight as to how scVI-tools’ differential expression module works for transcript expression (scVI), surface protein expression (TOTALVI), or chromatin accessibility (PeakVI). More precisely, we explain how it can:

approximate population-specific normalized expression levels

detect biologically relevant features

provide easy-to-interpret predictions

More importantly, this guide explains the function of the hyperparameters of the differential_expression method.

Approximating expression levels

Detecting relevant features

Providing easy-to-interpret predictions

Mask or queries for the compared populations \(A\) and \(B\).

Characterizes the null hypothesis.

composite hypothesis characteristics (when mode="change").

desired FDR significance level

Precises if expression levels are estimated using importance sampling

While considering different modalities, scVI, TOTALVI, and PeakVI share similar properties, allowing us to perform differential expression of transcripts, surface proteins, or chromatin accessibility, similarly. We first introduce some notations that will be useful in the remainder of this guide. In particular, we consider a deep generative model where a latent variable with prior \(z_n \sim \mathcal{N}_d(0, I_d)\) represents cell \(n\)’s identity. In turn, a neural network \(f^h_\theta\) maps this low-dimensional representation to normalized, expression levels.

A first step to characterize differences in expression consists in estimating state-specific expression levels. For several reasons, most scVI-tools models do not explicitly model discrete cell types. A given cell’s state often is unknown in the first place, and inferred with scvi-tools. In some cases, states may also have an intricate structure that would be difficult to model. The class of models we consider here assumes that a latent variable \(z\) characterizes cells’ biological identity. A key component of our differential expression module is to aggregate the information carried by individual cells to estimate population-wide expression levels. The strategy to do so is as follows. First, we estimate latent representations of the two compared states \(A\) and \(B\), using aggregate variational posteriors. In particular, we will represent state \(C\) latent representation with the mixture

where idx1 and idx2 specify which observations to use to approximate these quantities.

Once established latent distributions for each state, expression vectors \(h_{n} \in \mathbb{R}^F\) (\(F\) being the total number of features) are obtained as neural network outputs \(h_n = f^h_\theta(z_n)\). We note \(h^A_f, h^B_f\) the respective expression levels in states \(A, B\) obtained using this sampling procedure.

Once we have expression levels distributions for each condition, scvi-tools constructs an effect size, which will characterize expression differences. When considering gene or surface protein expression, log-normalized counts are a traditional choice to characterize expression levels. . Consequently, the canonical effect size for feature \(f\) is the log fold-change, defined as the difference between log expression between conditions,

As chromatin accessibility cannot be interpreted in the same way, we take \(\beta_f = h_{f}^B- h_{f}^A\) instead.

scVI-tools provides several ways to formulate the competing hypotheses from the effect sizes to detect DE features. When mode = "vanilla", we consider point null hypotheses of the form \(\mathcal{H}_{0f}: \beta_f = 0\). To avoid detecting features of little practical interest, e.g., when expression differences between conditions are significant but very subtle, we recommend users to use mode = "change" instead. In this formulation, we consider null hypotheses instead, such that

Here, \(\delta\) is an hyperparameter specified by delta. Note that when delta=None, we estimate this parameter in a data-driven fashion. A straightforward decision consists in detecting genes for which the posterior distribution of the event \(\lvert \beta_f \rvert \leq \delta\), that we denote \(p_f\), is above a threshold \(1 - \epsilon\).

The obtained gene sets may be difficult to interpret for some users. For this reason, we provide a data-supported way to select \(\epsilon\), such that the posterior expected False Discovery Proportion (FDP) is below a significance level \(\alpha\). To clarify how to compute the posterior expectation, we introduce two notations. We denote

the decision rule tagging \(k\) features of highest \(p_f\) as DE. We also note \(d^f\) the binary random variable taking value 1 if feature \(f\) is differentially expressed.

The False Discovery Proportion is a random variable corresponding to the ratio of the number of false positives over the total number of predicted positives. For the specific family of decision rules \(\mu^k, k\) that we consider here, the FDP can be written as

However, note that the posterior expectation of \(d^f\), denoted as \(\mathbb{E}_{post}[.]\), verifies \(\mathbb{E}_{post}[FDP_{d^f}] = p^f\). Hence, by linearity of the expectation, we can estimate the false discovery rate corresponding to \(k\) detected features as

Hence, for a given significance level \(\alpha\), we select the maximum detections \(k^*\), such that \(\mathbb{E}_{post}[FDP_{\mu^k}] \leq \alpha\), as illustrated below.

Counterfactual prediction

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
differential_expression
```

Example 2 (unknown):
```unknown
mode="change"
```

Example 3 (unknown):
```unknown
importance_sampling
```

Example 4 (unknown):
```unknown
mode = "vanilla"
```

Example 5 (unknown):
```unknown
mode = "change"
```

---

## Transfer learning — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/background/transfer_learning.html

**Contents:**
- Transfer learning
- Contents
- Transfer learning#
- Reference mapping with scArches#
  - Preliminaries#
  - Architectural surgery#
  - Training#

In scvi-tools, transfer learning is currently supported for the subset of models that represent the data in a lower-dimensional space (e.g., scVI, totalVI). For these particular models, which belong to a class of models called conditional variational autoencoders (cVAEs), transfer learning is tantamount to ingesting new data in order to analyze it in the context of some reference dataset. For this, we use the scArches approach [1].

The core logic for scArches is implemented in ArchesMixin.

Reference mapping with SCVI-Tools

CITE-seq reference mapping with totalVI

scArches is an approach that works with cVAEs. Suppose we have \(G\)-dimensional gene expression data represented by \(x\) and one categorical covariate with \(K\) categories that is represented via one-hot (i.e., the second category would be represented as \([0, 1, 0, ..., 0]\)). The first layer of the encoder with \(H\) hidden neurons of a cVAE with ReLU activation can be written as

where \(W_x^{(1)} \in \mathbb{R}^{H \times G}\) and \(W_s^{(1)} \in \mathbb{R}^{H \times K}\).

Now suppose our cVAE has been trained on data. The so-called “architectural surgery” with scArches augments the first layer with new parameters corresponding to \(L\) unseen categories in the query data (i.e., batches in single-cell language), which are represented in the one-hot vector \(s'\).

The first layer of the encoder is now specified as

where \(W_{s'} \in \mathbb{R}^{H \times L}\) is a new randomly initialized matrix. We note that in practice, there is only one matrix and not three separate matrices. Also, with scArches, the same architectural surgery is applied to the decoder, which is not shown here for brevity.

Some of the cVAEs in scvi-tools use the categorical one-hot encodings in all hidden layers in the encoder. For example, the option deeply_inject_covariates=True can be used in SCVI. Empirically, this improves removal of nuisance variation due to these covariates. In this case of “deep injection” there would be new parameters in each hidden layer. With two hidden layers this is written as

By default, the training of the model with the query data is performed with respect to only the new query-category specific parameters. Thus, all the previous parameters from the reference building stage are frozen. This results in a model in which the latent representation \(z\) (encoder output) does not change for reference data after the query step.

Mohammad Lotfollahi, Mohsen Naghipourfar, Malte D. Luecken, Matin Khajavi, Maren Büttner, Marco Wagenstetter, Ziga Avsec, Adam Gayoso, Nir Yosef, Marta Interlandi, Sergei Rybakov, Alexander V. Misharin, and Fabian J. Theis (2021), Mapping single-cell data to reference atlases by transfer learning., Nature Biotechnology.

Differential Expression

Variational Inference

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
ArchesMixin
```

Example 2 (unknown):
```unknown
deeply_inject_covariates=True
```

---

## Overview of the scvi-tools codebase — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/background/codebase_overview.html

**Contents:**
- Overview of the scvi-tools codebase
- Overview of the scvi-tools codebase#

Below is a static view of the scvi-tools codebase shown at the abstraction of discrete layers of components. Only select components are shown for each layer and only a single model is presented (scVI).

Counterfactual prediction

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

---

## Counterfactual prediction — scvi-tools

**URL:** http://127.0.0.1:9176/en/stable/user_guide/background/counterfactual_prediction.html

**Contents:**
- Counterfactual prediction
- Contents
- Counterfactual prediction#
- Preliminaries#
- In-distribution vs. out-of-distribution#
- Applications#

Once we have trained a model to predict a variable of interest or a generative model to learn the data distribution, we are often interested in making predictions for new samples. However, predictions over test samples may not reveal exactly what the model has learned about how the input features relate to the target variable of interest. For example, we may want to answer the question: How would the model predict the expression levels of gene Y in cell Z if gene X is knocked out? Even if we do not have an data point corresponding to this scenario, we can instead perturb the input to see what the model reports.

We are using the term “counterfactual prediction” here rather loosely. In particular, we are not following the rigorous definition of counterfactual prediction in the causality literature[1]. While closely related in spirit, we are making counterfactual queries with statistical models to gain some insight into what the model has learned about the data distribution.

Cartoon of the counterfactual prediction task across two conditions. This counterfactual prediction can be thought of as an interpolation of nearby points in the feature space originating from condition B.#

Suppose we have a trained model \(f_\theta\) that takes in a data point \(x\) (e.g., gene expression counts) and a condition \(c\) (e.g., treatment group) and returns a prediction \(\hat{y}\). Each data point takes the form of a tuple \((x,c) \in \mathcal{D}\). We can define a counterfactual query as a pair \((x,c')\) where \(c' \neq c\), and the respective model output as the counterfactual prediction, \(\hat{y}' = f_\theta(x,c')\).

We separate \(c\) here out from \(x\) to make the counterfactual portion of the query explicit, but it can be thought of as another dimension of \(x\).

Since we are working with statistical models rather than causal models, we have to be careful when we can rely on counterfactual predictions. At a high level, if we assume the true function relating the features to the target is smooth, we can trust counterfactual predictions for queries that are similar to points in the training data.

Say we have a counterfactual query \((x,c')\), and we have data points in the training set \((x',c')\) (i.e., \(\|x - x'\|\) is small). If our model predicts the \(y\) for \((x', c')\) well, we can reasonably trust the counterfactual prediction for \((x,c')\). Otherwise, if \((x,c')\) is very different from any point in the training data with condition \(c'\), we cannot make any guarantees about the accuracy of the counterfactual prediction. Dimensionality reduction techniques or harmonization methods may help create more overlap between the features \(x\) across the conditions, setting the stage for more reliable counterfactual predictions.

The most direct application of counterfactual prediction in scvi-tools can be found in the transform_batch kwarg of the get_normalized_expression() function. In this case, we can pass in a counterfactual batch label to get a prediction of what the normalized expression would be for a cell if it were a member of that batch. This can be useful if one wants to compare cells across different batches in the gene space.

The described approach to counterfactual prediction has also been used in a variety of applications, including:

characterizing cell-type-specific sample-level effects [2]

predicting chemical perturbation responses in different cell types [2][3]

predicting infection/perturbation responses across species [4]

For more details on how counterfactual prediction is used in another method implemented in scvi-tools, see the MrVI.

Judea Pearl. Causality. Cambridge university press, 2009.

Pierre Boyeau, Justin Hong, Adam Gayoso, Martin Kim, Jose L McFaline-Figueroa, Michael Jordan, Elham Azizi, Can Ergen, Nir Yosef (2024), Deep generative modeling of sample-level heterogeneity in single-cell genomics, bioRxiv.

Mohammad Lotfollahi, Anna Klimovskaia Susmelj, Carlo De Donno, Leon Hetzel, Yuge Ji, Ignacio L Ibarra, Sanjay R Srivatsan, Mohsen Naghipourfar, Riza M Daza, Beth Martin, Jay Shendure, Jose L McFaline‐Figueroa, Pierre Boyeau, F Alexander Wolf, Nafissa Yakubova, Stephan Günnemann, Cole Trapnell, David Lopez‐Paz, Fabian J Theis (2023), Predicting cellular responses to complex perturbations in high‐throughput screens, Molecular Systems Biology.

Mohammad Lotfollahi, F Alexander Wolf, Fabian J Theis (2019), scGen predicts single-cell perturbation responses, Nature Methods.

Overview of the scvi-tools codebase

Differential Expression

By The scvi-tools development team

© Copyright 2025, The scvi-tools development team..

**Examples:**

Example 1 (unknown):
```unknown
transform_batch
```

Example 2 (unknown):
```unknown
get_normalized_expression()
```

---
