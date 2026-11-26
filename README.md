# CSPC - Computer Science for Physics and Chemistry

My coursework repository. Practicals are organized in `PW<n>/` folders, with separate lab subfolders where applicable.

## Setup

Create the environment for a given lab:

```bash
conda env create -f "PW<n>/Lab <X>/environment.yml"
conda activate cspc
```

---

## PW1 - Lab A: Reproducible Foundations

**What I built:**

- added automated tests with pytest and compared the performance of the two implementations

**Speed comparison (loop vs NumPy):**

- loop : 5.162205 s

- numpy : 0.000188 s

- speed-up: 27464.53 x faster

**Tests:** all passing?

(yes / no) yes

**Conclusion:**

- the simulation works correctly and all tests pass successfully. the numpy implem-n is faster than the pure python loop, especially for a large number of atoms. i learned how to use pytest for automized testing and how numpy vectorization can improve the performance of numerical simulations.

---

## PW1 - Lab B: Data, Plotting, and Automation

**What I built:**

- read the observed decay data from a CSV file using NumPy

- plotted the observed data and the analytical decay law using Matplotlib

- created a Snakemake pipeline to automate the generation of the figure

**Data and analytical comparison:**

- the observed count decreases over time, following an exponential decay pattern

- the observed data matches the analytical decay law reasonably well

**Snakemake:**

- the pipeline takes `decay_observed.csv` as input and runs `plot.py` to generate `figure.png`

- Snakemake only reruns the plotting step when the input or required files have changed

**Conclusion:**

- the observed decay data follows the expected exponential decay behavior. i learned how to read numerical data with NumPy, create plots with Matplotlib, and use Snakemake to automate a data processing workflow.

---

## PW2 - Lab A: Motion from Tracking Data

**What I built:**

- read the free-fall position data from a CSV file using NumPy

- calculated velocity and acceleration using numerical differentiation with `np.gradient`

- integrated acceleration and velocity numerically to recover velocity and position

- plotted position, velocity, and acceleration using Matplotlib

**Results:**

- mean acceleration: -8.5797 m/s²

- acceleration standard deviation: 28.7161 m/s²

- maximum difference between the original and recovered position: 0.7846 m

**Noise observation:**

- differentiation amplifies measurement noise

- applying differentiation twice makes the acceleration much noisier than the original position data

**Integration:**

- numerical integration was used to recover velocity from acceleration and position from velocity (`cumulative_trapezoid`)

- the recovered position differed from the original position by at most 0.7846 m

- integration partly suppresses the noise introduced by differentiation, because it's a sum and some errors get cancelled

**Conclusion:**

- the motion data was successfully processed to obtain velocity and acceleration from position measurements. the acceleration is noisy because numerical differentiation amplifies measurement noise. integrating the data back showed that the original position can be recovered reasonably well, with a maximum difference of about 0.78 m. i learned how to use NumPy for numerical differentiation and integration and how noise affects numerical calculations.

---

## PW2 - Lab B: Optimization in Chemistry

**What I built:**

- compared three optimization methods: Gradient Descent, Newton's method, and SLSQP

- used optimization methods for reaction rate fitting and chemical equilibrium

- analyzed titration data to find the equivalence point

**Optimization methods:**

- tested the three methods first on a simple convex function

- all three methods found the same minimum at `x = 3`

- then tested the methods on a harder function with several stationary points

- Gradient Descent starting from `x = 0` converged to approximately `x = -1.30`

- Gradient Descent starting from `x = 2` also converged to approximately `x = -1.30`

- Newton's method starting from `x = 0` converged to approximately `x = 0.17`

- this point is a local maximum because `d2g < 0`

- Newton's method starting from `x = 2` converged to approximately `x = 1.13`

- this point is a local minimum because `d2g > 0`

- SLSQP starting from `x = 0` converged to approximately `x = -1.30`

- SLSQP starting from `x = 2` also converged to approximately `x = -1.30`

- the methods did not always agree because the harder function has several stationary points

- the starting point changed the result of Newton's method: starting from `x = 0` led to a local maximum, while starting from `x = 2` led to a local minimum

**Reaction rate fitting:**

- used the first-order reaction model `C(t) = C0 * exp(-k*t)` to fit noisy concentration data

- created a total squared error function to measure the difference between the measured and predicted concentrations

- used SLSQP to find the value of `k` that minimized the total error

- the fitted rate constant was approximately `k = 0.262`

- plotted the measured concentration data together with the fitted curve in `kinetics.png`

**Chemical equilibrium:**

- studied the reaction `H2 + I2 <=> 2HI`, starting with `1 mol` of `H2` and `1 mol` of `I2`

- represented the reaction using the extent `x`, where `H2 = 1-x`, `I2 = 1-x`, and `HI = 2x`

- solved the equilibrium condition in two ways: Newton root-finding and SLSQP by minimizing the squared imbalance

- both methods gave approximately `x = 0.66`

- this gives equilibrium amounts of approximately `0.34 mol H2`, `0.34 mol I2`, and `1.33 mol HI`

- plotted how the amounts change with reaction extent and marked the equilibrium point in `equilibrium.png`

**Titration:**

- analyzed titration data by plotting pH against the volume of titrant added

- calculated the slope of the titration curve to identify the equivalence point

- the equivalence point was found at `50 mL`

- at the equivalence point, the pH changes most rapidly and the slope reaches its maximum

- created two plots side by side: pH vs volume and slope vs volume

- marked the equivalence point on both plots

- saved the result as `titration.png`

**Conclusion:**

- this lab showed that different optimization methods can behave differently when a function has several stationary points

- I learned that Newton's method finds stationary points, so it can converge to either a minimum or a maximum depending on the starting point

- I also learned that the starting point can strongly affect the result of an optimization method

- SLSQP was useful for constrained optimization because bounds could be placed on the variables

- optimization methods can be applied to real chemistry problems such as fitting reaction rate constants, finding chemical equilibrium, and identifying the equivalence point of a titration

---

# PW3 - Data, Distributions, Testing, and Causation

**Data**

- Dataset 1: Heart Disease (Cleveland), Kaggle / UCI, 303 patients (164 healthy, 139 with heart disease)

- Dataset 2: `chemicals_cancer.csv`, synthetic, 1000 patients (benzene, cadmium, pollution index, age, malignancy)

**What I built**

- `heart_disease.py`: loaded the heart data with pandas, plotted and tested the distributions, compared the two groups and measured the age / heart rate relationship

- `chemicals_cancer.py`: measured the association of each chemical with malignancy and tested whether a third variable creates it

- bonus: entropy of the `target` column

**Distributions and normality (Session 1)**

- histograms of `age`, `chol`, `trestbps` and `thalach` are saved in `distributions.png`

- `age` and `thalach` are roughly bell-shaped, with a slight tail to the left (skewness -0.21 and -0.53)

- `trestbps` has a tail to the right (skewness 0.70)

- `chol` is clearly skewed to the right, with a few very high values up to 564 (skewness 1.13)

- normality was checked with Q-Q plots (`qq_plots.png`) and with the Shapiro-Wilk test (null hypothesis: the data is normal, so p < 0.05 means evidence against normality)

- Shapiro-Wilk p-values: `age` 0.006, `chol` ~0, `trestbps` 2e-6, `thalach` 7e-5

- verdict: none of the four variables is normal at the 5% level

- `age` and `thalach` are only mildly non-normal (the p-values are not extreme and the histograms are close to a bell), while `chol` and `trestbps` are clearly not normal

- because of these verdicts I chose a test that does not assume normality (Mann-Whitney U) in Session 2

**Heart rate comparison (Task 4)**

- split `thalach` into healthy (`target = 0`, n = 164) and heart disease (`target = 1`, n = 139)

- test: Mann-Whitney U, because `thalach` is not normal and the test compares the ranks of the values

- p-value = 1.9e-13, far below 0.05

- mean maximum heart rate with the standard error of the mean (SEM = std / sqrt(n)):

  - healthy: 158.4 ± 1.5 beats/min

  - heart disease: 139.3 ± 1.9 beats/min

- plot: bar chart of the two means with SEM error bars in `task4_heart_rate.png`

- the bars differ by about 19 beats/min, which is much larger than the error bars, so the picture agrees with the test

- conclusion: patients with heart disease reach a lower maximum heart rate than healthy patients, and the difference is statistically significant

**Age and heart rate (Task 5)**

- Pearson r = -0.39, which indicates a negative correlation

- scatter plot in `task5_correlation.png`

- older patients tend to have a lower maximum heart rate, but the relationship is only moderate because the points are quite spread out

**Chemical mystery**

**Naive analysis (Task 6)**

- benzene vs malignancy: r = 0.385

- cadmium vs malignancy: r = 0.880

- scatter plots in `task6_scatterplots.png`

- at face value cadmium looks like the cause, because its correlation with malignancy is much stronger than benzene's

**Looking again (Task 7)**

- suspected third variable: `pollution_index`

- the correlation matrix shows that the pollution index is almost identical to cadmium (r = 0.98) and strongly related to malignancy (r = 0.90), while it is almost unrelated to benzene (r = 0.05)

- so pollution could be influencing both cadmium and malignancy

- I kept only the patients with a similar pollution index (between 40 and 60, 199 patients) and recomputed the correlations:

  - benzene: r went from 0.385 to 0.702, the association remained and became stronger

  - cadmium: r went from 0.880 to 0.316, the association became much weaker

- possible explanation: in the full dataset, pollution and cadmium vary together, while pollution is also associated with malignancy. This may partly explain why cadmium initially appeared so strongly associated with malignancy

- when the pollution range is restricted, the cadmium association becomes weaker

- benzene is almost unrelated to pollution in the full dataset, and its association with malignancy remains strong in the selected group

- cadmium keeps a smaller positive correlation (0.32), because the pollution index still varies within the 40–60 range

- result: the analysis suggests that the original cadmium association may partly reflect confounding by pollution, while the benzene association remains strong in the selected group

- this analysis alone cannot prove that benzene is the real cause of malignancy; further analysis would be needed to establish causation

**Bonus (Entropy of **`target`**)**

- proportions: 54.1% healthy, 45.9% heart disease

- Shannon entropy H = -sum(p * log2(p)) = 0.995 bits, where the maximum for two categories is 1 bit

- the column is almost perfectly balanced, so guessing the class without additional information is similar to flipping a coin

**Conclusion**

- heart disease patients have a clearly lower maximum heart rate than healthy patients (about 19 beats/min), and maximum heart rate decreases with age

- in the chemical dataset, the initial analysis pointed to cadmium (r = 0.88 against 0.38 for benzene), but after restricting the pollution index to a similar range, the cadmium association became much weaker while the benzene association remained strong

- the results suggest that pollution may partly explain the original cadmium correlation, but they do not prove that benzene causes malignancy

- I learned how to check normality before choosing a statistical test, why a mean should be considered together with its uncertainty, and why correlation does not necessarily mean causation because a third variable can influence the observed relationship between two variables

---

# PW4 – Supervised and Unsupervised Machine Learning

## How to run

From the `CSPC` repository:

```bash
conda activate cspc

cd PW4

snakemake --cores 1
```

The workflow uses NumPy, pandas, Matplotlib, scikit-learn, `ucimlrepo`, and Snakemake. If `data/concrete.csv` is missing, `fetch_concrete.py` downloads it from UCI. The analysis scripts write tables and figures to `results/`.

## Session A – Concrete compressive strength

### A1–A3. Data, cleaning, and split

The UCI Concrete Compressive Strength dataset contains 1,030 observations. I checked the original column order against the UCI variable names before renaming them.

| Column | Measurement | Unit |

|---|---|---|

| `cement` | Cement | kg/m³ |

| `slag` | Blast-furnace slag | kg/m³ |

| `ash` | Fly ash | kg/m³ |

| `water` | Water | kg/m³ |

| `superplastic` | Superplasticizer | kg/m³ |

| `coarse_agg` | Coarse aggregate | kg/m³ |

| `fine_agg` | Fine aggregate | kg/m³ |

| `age` | Curing age | days |

| `strength` | Compressive strength | MPa |

There were ****25 exact duplicates**** and ****zero missing values****. I removed the duplicates before splitting because copies of the same observation could end up in both sets and make the test score look better. The cleaned dataset has ****1,005 rows****, with ****804 for training**** and ****201 for testing**** using an 80/20 split and `random_state=42`.

Coarse aggregate, fine aggregate, and cement have much larger numerical values than superplasticizer. Strength generally increases with cement content, with a wide spread at the same cement amount. Very young concrete tends to be weaker. The increase with age is strongest early on and appears to flatten at later ages.

![Strength versus cement content and age](results/A_strength.png)

### A4. Linear regression

The fitted equation is:

```text
predicted strength = -23.389347

                     + 0.116667 × cement

                     + 0.098066 × slag

                     + 0.084585 × ash

                     - 0.131391 × water

                     + 0.331480 × superplastic

                     + 0.015522 × coarse_agg

                     + 0.020649 × fine_agg

                     + 0.110642 × age
```

The prediction and intercept are in MPa. The ingredient coefficients are in MPa per (kg/m³), and the age coefficient is in MPa per day.

| Train RMSE (MPa) | Test RMSE (MPa) | Test MAE (MPa) | Train R² | Adjusted train R² | Test R² |

|---:|---:|---:|---:|---:|---:|

| 10.002 | 11.191 | 8.895 | 0.610 | 0.606 | 0.580 |

RMSE gives more weight to large errors. MAE gives the average absolute error. R² compares the model with a prediction based on the mean, and adjusted R² penalizes the number of features.

![Test residuals against age on a log scale](results/A_residuals.png)

I calculated the residual as actual minus predicted strength. The average residual was ****−10.41 MPa**** through day 7, ****+4.98 MPa**** at day 28, and ****+9.20 MPa**** from days 29 to 90. The model overpredicts early strength and underpredicts at intermediate ages. This pattern suggests that a constant increase per day misses the shape of the curing process.

### A5. Polynomial regression

I used polynomial powers and interactions, followed by standardization and linear regression. I omitted the constant polynomial feature because the regression fits an intercept. The scaler was fitted on training data inside the pipeline.

| Degree | Features | Train RMSE | Test RMSE | Train R² | Adjusted train R² | Test R² |

|---:|---:|---:|---:|---:|---:|---:|

| 1 | 8 | 10.002 | 11.191 | 0.610 | 0.606 | 0.580 |

| 2 | 44 | 6.989 | 8.308 | 0.809 | 0.798 | 0.769 |

| 3 | 164 | 4.396 | 5.957 | 0.925 | 0.905 | 0.881 |

| 4 | 494 | 2.147 | 98.944 | 0.982 | 0.953 | −31.816 |

I would choose ****degree 3**** because it has the lowest test RMSE on this split. Degree 4 fits 494 features using 804 training rows. Its training error falls, but its test error increases sharply. Even adjusted training R² increases, so it does not protect against this overfitting by itself.

### A6. Classification with KNN and a decision tree

I defined class `1` as strength of at least ****40 MPa****. Strength was excluded from the inputs. The stratified split kept the proportion of class `1` at ****35.82%**** in both sets.

#### KNN

I used uniform voting and Euclidean distance. I scaled the inputs before KNN because features with larger numerical scales can dominate the distance.

| K | Train accuracy | Test accuracy |

|---:|---:|---:|

| 1 | 99.75% | 83.08% |

| 3 | 93.41% | 80.10% |

| 5 | 90.67% | 81.59% |

| 7 | 89.30% | 83.58% |

| 15 | 84.83% | 82.59% |

| 25 | 84.08% | 80.60% |

| 51 | 80.47% | 78.11% |

| 101 | 75.75% | 73.63% |

![KNN accuracy by number of neighbors](results/A_knn.png)

I kept ****K = 5**** because it uses a small neighborhood while reducing the influence of a single point. At this K, test accuracy was ****81.59% with scaling**** and ****80.60% without scaling****.

| Random seed | Test accuracy at K = 5 |

|---:|---:|

| 0 | 80.10% |

| 1 | 86.57% |

| 2 | 86.07% |

| 3 | 86.07% |

| 4 | 83.58% |

The spread across these splits was ****6.47 percentage points****. K = 7 scored about 2 points higher on the original split, and scaling improved K = 5 by about 1 point. Both differences are small relative to the variation across splits.

#### Decision tree

I used entropy to choose splits by information gain, fixed `random_state=0`, and kept `min_samples_leaf=1` so I could examine the effect of changing the depth limit. The tree uses thresholds on individual features, so I kept the inputs in their original units.

| Max depth | Actual depth | Leaves | Train accuracy | Test accuracy |

|---:|---:|---:|---:|---:|

| 1 | 1 | 2 | 75.50% | 70.15% |

| 2 | 2 | 4 | 75.50% | 70.15% |

| 3 | 3 | 8 | 83.96% | 79.60% |

| 4 | 4 | 16 | 86.94% | 82.59% |

| 5 | 5 | 26 | 88.93% | 84.58% |

| 6 | 6 | 38 | 93.03% | 84.08% |

| 8 | 8 | 61 | 97.26% | 85.57% |

| Unlimited | 11 | 80 | 99.75% | 88.06% |

![Decision tree accuracy by depth](results/A_tree.png)

I chose ****depth 5****. It has 26 leaves and is easier to read than the unlimited tree, which has 80 leaves and scores 3.48 points higher on this split. The train–test gap grows from ****4.35 points**** at depth 5 to ****11.69 points**** in the unlimited tree.

The root asks whether ****age ≤ 42 days****. For younger samples, the next question is ****cement ≤ 257.70 kg/m³****. For older samples, it is ****superplasticizer ≤ 6.45 kg/m³****. Curing age makes sense at the root because cement hydration and strength development depend on time. [Top two levels of the tree](results/A_tree_top.txt)

### A7. Classification metrics and threshold

| Model | TP | FP | FN | TN | Accuracy | Precision | Recall | F1 |

|---|---:|---:|---:|---:|---:|---:|---:|---:|

| KNN, K = 5 | 53 | 18 | 19 | 111 | 0.816 | 0.746 | 0.736 | 0.741 |

| Tree, depth 5 | 58 | 17 | 14 | 112 | 0.846 | 0.773 | 0.806 | 0.789 |

A ****false positive**** is the dangerous error in this exercise because a mix below 40 MPa is predicted to pass. I would track the false-positive count and rate, and use precision to see what fraction of predicted passes actually meet the requirement. Recall measures how many of the truly strong mixes are detected, and F1 combines precision and recall.

For KNN, the confusion matrix is written as `[[TN, FP], [FN, TP]]`.

| Threshold | Confusion matrix | Precision | Recall |

|---:|---|---:|---:|

| 0.3 | `[[101, 28], [8, 64]]` | 0.696 | 0.889 |

| 0.5 | `[[111, 18], [19, 53]]` | 0.746 | 0.736 |

| 0.7 | `[[118, 11], [29, 43]]` | 0.796 | 0.597 |

| 0.9 | `[[127, 2], [49, 23]]` | 0.920 | 0.319 |

I chose ****0.9**** for this exercise because avoiding false passes is the priority. With five neighbors, this requires all five to vote for class `1`. Compared with 0.5, false positives fall from ****18 to 2****, while false negatives rise from ****19 to 49****. The model and threshold choices are exploratory because the same test split was used to compare them.

### A8. Feature importance

The standardized coefficient gives the change in predicted strength per training standard deviation of the feature. The tree importance is based on sample-weighted entropy reduction. Permutation importance is the drop in test F1 after shuffling one feature, reported as mean ± standard deviation across 20 shuffles.

| Feature | Raw coefficient | Standardized coefficient | Tree entropy | KNN permutation | Tree permutation |

|---|---:|---:|---:|---:|---:|

| Cement | 0.117 | 12.119 | 0.253 | 0.148 ± 0.032 | 0.170 ± 0.033 |

| Slag | 0.098 | 8.437 | 0.036 | 0.064 ± 0.028 | 0.009 ± 0.009 |

| Fly ash | 0.085 | 5.440 | 0.037 | 0.017 ± 0.018 | 0.000 ± 0.000 |

| Water | −0.131 | −2.828 | 0.095 | 0.038 ± 0.028 | 0.012 ± 0.013 |

| Superplasticizer | 0.331 | 1.971 | 0.164 | 0.036 ± 0.026 | 0.188 ± 0.032 |

| Coarse aggregate | 0.016 | 1.199 | 0.011 | 0.029 ± 0.020 | 0.002 ± 0.003 |

| Fine aggregate | 0.021 | 1.670 | 0.091 | 0.058 ± 0.022 | 0.072 ± 0.019 |

| Age | 0.111 | 6.895 | 0.313 | 0.157 ± 0.030 | 0.165 ± 0.031 |

![Feature importance comparison](results/A_importance.png)

By absolute raw coefficient, the top three are superplasticizer, water, and cement. After standardization, the top three are cement, slag, and age. The raw coefficients describe a one-unit change, which can represent very different amounts of variation across features.

Cement and age rank highly across the models, and the linear coefficient for water is negative. This is consistent with the importance of curing and the water-to-cement ratio. The main models use water and cement separately, so the scores do not measure the ratio directly. The importance scores tell us what helps prediction. Correlated ingredients and differences between recipes prevent us from using those scores to establish causation.

### Bonus A. Features based on concrete chemistry

| Linear model | Features | Test R² |

|---|---:|---:|

| Original inputs | 8 | 0.580 |

| Replace age with `log(age)` | 8 | 0.804 |

| Also replace water with `water / (cement + slag + ash)` | 8 | 0.806 |

Using log age accounts for the slowing rate of strength gain during curing. The water-to-binder ratio gives a small further improvement. With eight features, the model scores above degree 2 (0.769), while degree 3 still scores highest (0.881).

## Session B – Wine chemistry

### B1–B2. Dataset and raw PCA

The UCI Wine dataset contains ****178 wines****, ****13 chemical measurements****, and ****three cultivars**** from the same Italian region. The measurements include alcohol, malic acid, ash, ash alkalinity, magnesium, phenols, color intensity, hue, the OD280/OD315 absorbance ratio, and proline. I kept the cultivar labels out of the PCA and clustering.

Proline has the largest range and sample standard deviation (****1,402.00**** and ****314.91****), followed by magnesium (****92.00**** and ****14.28****). Nonflavanoid phenols have the smallest (****0.53**** and ****0.124****), followed by hue (****1.23**** and ****0.229****).

Raw PC1 explains ****99.81%**** of the variance. Its proline loading is ****0.999823****, compared with ****0.017868**** for magnesium. Raw PCA centers the inputs and keeps their original scales. Proline dominates because it varies much more numerically, so I would scale the measurements before using PCA to summarize the chemical profile. [Full sorted raw PC1 loadings](results/B_raw_pc1.csv)

### B3. PCA after scaling

After standardization, the means were approximately zero and the population standard deviations were one. The first two components explain ****55.41%**** of the variance. It takes ****8 components**** to reach 90%.

| PC | Explained variance | Cumulative |

|---:|---:|---:|

| 1 | 36.20% | 36.20% |

| 2 | 19.21% | 55.41% |

| 3 | 11.12% | 66.53% |

| 4 | 7.07% | 73.60% |

| 5 | 6.56% | 80.16% |

| 6 | 4.94% | 85.10% |

| 7 | 4.24% | 89.34% |

| 8 | 2.68% | 92.02% |

| 9 | 2.22% | 94.24% |

| 10 | 1.93% | 96.17% |

| 11 | 1.74% | 97.91% |

| 12 | 1.30% | 99.20% |

| 13 | 0.80% | 100.00% |

![Scree plot and cumulative explained variance](results/B_scree.png)

| PC1 measurement | Loading | PC2 measurement | Loading |

|---|---:|---|---:|

| Flavanoids | 0.423 | Color intensity | 0.530 |

| Total phenols | 0.395 | Alcohol | 0.484 |

| OD280/OD315 | 0.376 | Proline | 0.365 |

| Proanthocyanins | 0.313 | Ash | 0.316 |

| Hue | 0.297 | Magnesium | 0.300 |

| Proline | 0.287 | Malic acid | 0.225 |

| Alcohol | 0.144 | Total phenols | 0.065 |

| Magnesium | 0.142 | Proanthocyanins | 0.039 |

| Ash | −0.002 | Nonflavanoid phenols | 0.029 |

| Color intensity | −0.089 | Flavanoids | −0.003 |

| Ash alkalinity | −0.239 | Ash alkalinity | −0.011 |

| Malic acid | −0.245 | OD280/OD315 | −0.164 |

| Nonflavanoid phenols | −0.299 | Hue | −0.279 |

Positive PC1 is associated with higher flavanoids, total phenols, and OD280/OD315. Negative PC1 is associated with higher nonflavanoid phenols, malic acid, and ash alkalinity. Positive PC2 is associated with stronger color, higher alcohol, and more proline. Higher hue and OD280/OD315 pull PC2 in the negative direction. I can see about ****three groups**** in the scatterplot, with some overlap near the middle.

![Wine samples on the first two scaled principal components](results/B_pca_plain.png)

### B4. K-Means and the elbow

I used `k-means++` to spread out the initial centers and a maximum of 300 iterations. With `k=3` and `n_init=1`, the starting centers can lead to different local minima.

| Seed | Inertia |

|---:|---:|

| 0 | 1277.928 |

| 1 | 1278.761 |

| 2 | 1277.928 |

| 3 | 1277.928 |

| 4 | 1279.966 |

| 5 | 1278.761 |

| 6 | 1282.464 |

| 7 | 1278.761 |

I used `n_init=10` for the sweep so K-Means could keep the run with the lowest inertia from ten starts. I fixed the seed at 0 for reproducibility.

| k | Inertia |

|---:|---:|

| 1 | 2314.000 |

| 2 | 1659.008 |

| 3 | 1277.928 |

| 4 | 1180.738 |

| 5 | 1110.365 |

| 6 | 1044.470 |

| 7 | 995.995 |

| 8 | 944.559 |

| 9 | 913.197 |

| 10 | 864.578 |

![Inertia versus number of clusters](results/B_elbow.png)

I chose ****k = 3****. Inertia drops by about 655 from k = 1 to 2 and 381 from k = 2 to 3, then by only about 97 when adding the fourth cluster. Minimizing inertia alone favors more clusters. With one center for each sample, inertia would be zero.

### B5. Cluster centers

The centers were converted back to the original measurement scales using the inverse scaler.

| Measurement | Cluster 0 | Cluster 1 | Cluster 2 |

|---|---:|---:|---:|

| Number of wines | 65 | 51 | 62 |

| Alcohol | 12.251 | 13.134 | 13.677 |

| Malic acid | 1.897 | 3.307 | 1.998 |

| Ash | 2.231 | 2.418 | 2.466 |

| Ash alkalinity | 20.063 | 21.241 | 17.463 |

| Magnesium | 92.738 | 98.667 | 107.968 |

| Total phenols | 2.248 | 1.684 | 2.848 |

| Flavanoids | 2.050 | 0.819 | 3.003 |

| Nonflavanoid phenols | 0.358 | 0.452 | 0.292 |

| Proanthocyanins | 1.624 | 1.146 | 1.922 |

| Color intensity | 2.973 | 7.235 | 5.454 |

| Hue | 1.063 | 0.692 | 1.065 |

| OD280/OD315 | 2.803 | 1.697 | 3.163 |

| Proline | 510.169 | 619.059 | 1100.226 |

- ****Cluster 0**** has the lowest color intensity, alcohol, and proline.

- ****Cluster 1**** has the highest color intensity and malic acid, and the lowest flavanoids and hue.

- ****Cluster 2**** has the highest proline, alcohol, total phenols, and flavanoids.

![PCA scores colored by K-Means cluster](results/B_pca_clusters.png)

### B6. Comparing clusters with cultivars

I revealed the cultivar labels after fitting the models. For each cluster, I counted the wines belonging to its most common cultivar, summed those counts, and divided by 178. Cluster IDs are assigned independently in each run.

| K-Means input | Agreement | Contingency table |

|---|---:|---|

| Raw features | 125/178 = 70.22% | [Raw](results/B_crosstab_raw.csv) |

| All 13 scaled features | 172/178 = 96.63% | [Scaled](results/B_crosstab_scaled.csv) |

| First two scaled PCs | 172/178 = 96.63% | [Two PCs](results/B_crosstab_two_PCs.csv) |

Proline dominates the distances between raw samples. After scaling, the other chemical measurements contribute more evenly and cultivar agreement improves. The first two PCs keep enough information about phenols, alcohol, and color to match the full scaled dataset's agreement, though the two methods assign some individual wines differently. The agreement suggests that cultivar is closely associated with the chemical profiles in this dataset.

### Bonus B. Supervised classification

I used a stratified 75/25 split with seed 42 and KNN with five neighbors. The scaler and PCA were fitted on the training set inside each pipeline.

| Inputs | Test accuracy |

|---|---:|

| All 13 scaled features | 42/45 = 93.33% |

| First two scaled PCs | 42/45 = 93.33% |

The supervised models learned from cultivar labels and were evaluated on held-out wines. K-Means was fitted on all 178 wines, and its clusters were matched to the majority cultivars in those same wines. These scores answer different questions.

### B7. Snakemake verification

| Check | Result |

|---|---|

| `snakemake -n` from a clean directory | Listed `fetch`, `session_a`, `session_b`, and `all`. |

| `snakemake --cores 1` without `data/` and `results/` | Recreated the concrete CSV and generated the outputs for both sessions. |

| Rerun with the same files | Reported `Nothing to be done` because the outputs were present and up to date. |

| Change `CHOSEN_K` from 5 to 7 and rerun | Ran `session_a` and `all`. Session A depends on `sessionA.py`, so the edit triggered its outputs to rebuild. The concrete CSV was already available and Session B was up to date. |

The final results use ****K = 5****. The main outputs are [`A_metrics.csv`](results/A_metrics.csv) and [`B_agreement.csv`](results/B_agreement.csv). Snakemake also tracks the supporting tables and plots.

## References

- Yeh, I. (1998). **Concrete Compressive Strength** [Dataset]. UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C5PK67)

- Aeberhard, S., & Forina, M. (1992). **Wine** [Dataset]. UCI Machine Learning Repository. [DOI](https://doi.org/10.24432/C5PC7J)

---

## PW5 - Signal Processing: Earthquake Distance and Magnitude

I used three ground-velocity channels (vertical Z, north–south N, and east–west E) to find the P- and S-wave arrivals. I used their time difference to estimate the distance and combined the distance with the peak horizontal ground velocity to estimate the magnitude.

### Run the practical

Place `seismogram_A.csv` and `seismogram_B.csv` from Moodle in `PW5/data/`. From the CSPC repository root, run the following in the VS Code terminal.

```bash
conda activate cspc
cd PW5
snakemake --cores 1
```

The workflow uses NumPy, pandas, SciPy, Matplotlib, and Snakemake. It writes the figures, event table, and summary to `PW5/results/`.

### 1. The raw record

The samples are 0.01 s apart, giving a rate of 100 Hz. I converted velocity from m/s to mm/s for the plots. In record A, the first, weaker burst near 108 s is clearest on Z. The later shaking from about 144 s is much larger on N and E. The first 60 s show small oscillations on all three channels, so the station was already moving slightly before either wave arrived.

![Raw Z, N and E channels](PW5/results/01_record.png)

![First 60 seconds on all channels](PW5/results/02_quiet_zoom.png)

### 2. The FFT and the background spectrum

The FFT gives one complex coefficient per sample. The amplitude plot uses `2 * abs(X) / N`, and `fftfreq` gives each coefficient its frequency in Hz. For a real signal, the coefficients at opposite frequencies are complex conjugates, so their magnitudes are equal.

The first 60 s show strong microseism peaks near 0.15 and 0.25 Hz, with most background motion below 0.5 Hz. The earthquake adds a broad band of motion, with the strongest addition inside the passband around 1–3 Hz. The full spectrum also gains energy below 0.5 Hz from the late, slow motion visible in the spectrogram.

![FFT amplitude versus array index and frequency](PW5/results/03_fft.png)

![Positive-frequency amplitudes for the quiet and full records](PW5/results/04_noise_spectrum.png)

### 3. The inverse FFT and the band-pass

The `allclose` check returned `True` for both recordings. This round trip shows that the spectrum retains the information needed to reconstruct the signal. After setting frequency bins to zero, the inverse FFT reconstructs the time series using the bins I kept.

The filter keeps 0.5–10 Hz on both sides of zero. The lower cutoff suppresses the strongest background peaks below 0.5 Hz. The higher cutoff keeps the broad P-wave band visible up to 10 Hz while discarding weaker high-frequency content. The removed trace shows small background oscillations before the earthquake and larger, slow oscillations later. This is consistent with the filter also removing some of the low-frequency surface-wave motion.

![Velocity removed by the band-pass](PW5/results/05_removed.png)

### 4. Envelope windows

I smoothed the absolute velocity over 0.5 s. For the horizontals I first combined the filtered N and E channels using `sqrt(N**2 + E**2)`. A 0.05 s window follows individual oscillations, so the envelope still wiggles. A 5 s window spreads each onset across several seconds and can blur the separation between arrivals. The 0.5 s window smooths the oscillations while keeping the onset sharper.

![Vertical envelope at three window sizes and combined horizontal envelope](PW5/results/06_envelopes.png)

### 5. Picking the arrivals

I picked P at the first sample where the Z envelope exceeded 5% of its maximum. I picked S at the first sample more than 2 s after P where the horizontal envelope exceeded 10% of its maximum. In A, the P arrival was **108.42 s** and the S arrival was **144.08 s**. With `find_peaks`, the strongest horizontal envelope peak was at **152.03 s**, which is 7.95 s after the S arrival. Using the peak would overestimate the distance by about **68.25 km**.

![Raw channels with P and S arrivals and the horizontal peak](PW5/results/07_arrivals.png)

### 6. Distance and origin time

With P and S speeds of 6.2 and 3.6 km/s, I calculated the distance as `R = (tS - tP) / (1/3.6 - 1/6.2)`. An S pick that moves by 1 s changes the distance by **8.58 km**. Using `tP - R / 6.2`, I estimated the origin at **59.04 s** on recording A’s time axis and **59.08 s** on B’s.

### 7. Spectrogram

The spectrogram shows where each frequency band is active in time. I used 256 samples per segment and plotted the raw Z channel up to 10 Hz. The P arrival near 108 s produces the first broad burst, with visible energy reaching the top of the plotted band at 10 Hz. The S arrival near 144 s is brighter at lower frequencies, particularly below about 3 Hz. After about 160 s, a persistent band below 1 Hz is consistent with the lowest-frequency surface waves. A single FFT of the whole record combines these periods, so it cannot tell me which burst came first.

![Raw Z spectrogram with P and S arrival markers](PW5/results/08_spectrogram.png)

### 8. Peak ground velocity and magnitude

I calculated PGV from the maximum of `sqrt(N**2 + E**2)` over the raw record and multiplied by 100 to convert m/s to cm/s. The `log10(R)` term compensates for the smaller ground motion measured farther away. If I left it out, the same earthquake would generally appear weaker at the more distant station. Doubling the distance adds `log10(2) / 0.55 ≈ 0.55` magnitude units to the distance correction. At the same distance, a one-unit increase in magnitude in the **given calibration** requires a PGV multiplier of `10**0.55 ≈ 3.55`.

### 9. Results for both earthquakes

Both records use the same filter, windows, thresholds, and wave speeds. The figures use record A. [Event table](PW5/results/events.csv) · [Summary](PW5/results/report.txt)

| Record | P arrival (s) | S arrival (s) | Distance (km) | PGV (cm/s) | Magnitude |
|---|---:|---:|---:|---:|---:|
| A | 108.42 | 144.08 | 306.13 | 1.5105 | 6.66 |
| B | 84.25 | 102.43 | 156.07 | 0.5711 | 5.36 |

Earthquake **B was closer**, and earthquake **A was stronger**.

### 10. Snakemake workflow

`analyse` reads both recordings and creates the event table and figures. `report` reads the table and creates the text summary. `all` requests those outputs.

| Check | Observed result |
|---|---|
| Run with no results directory | `analyse` built the table and figures, then `report` built the summary and `all` completed. |
| Run again without edits | Snakemake reported `Nothing to be done` because the outputs were current. |
| Change only the wording in `report.py` | `report` and `all` reran. The analysis inputs stayed the same. |
| Change the upper cutoff from 10 Hz to 9 Hz in `analyse.py` | `analyse`, `report`, and `all` reran. The summary depended on the rebuilt event table. |

I tested these edits in a separate copy. The figures and event table above use the original 10 Hz cutoff. A wording edit can reuse the existing analysis, while a filter edit updates every output that depends on it.
