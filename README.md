# AI Engineering Practice

A hands-on roadmap for learning AI engineering from Python fundamentals to
production-ready machine learning and LLM applications.

## Learning roadmap

| Module | Topics | Practical exercise |
|---|---|---|
| [01. Python foundations](#1-python-foundations) | Syntax, collections, functions, classes, typing, testing | Build a reusable data utility module |
| [02. Math and data](#2-math-and-data) | Linear algebra, statistics, NumPy, pandas | Analyze a dataset and write a clean report |
| [03. Classical machine learning](#3-classical-machine-learning) | Regression, classification, clustering, feature engineering | Train and evaluate a baseline model |
| [04. Deep learning](#4-deep-learning) | Tensors, neural networks, backpropagation, PyTorch | Build an image or text classifier |
| [05. Natural language processing](#5-natural-language-processing) | Tokenization, embeddings, transformers | Build a text classifier and similarity search |
| [06. LLM applications](#6-llm-applications) | Prompts, tools, RAG, agents, evaluation | Create a retrieval-grounded Q&A application |
| [07. MLOps](#7-mlops) | Experiment tracking, model serving, monitoring, CI/CD | Package and deploy a model API |
| [08. Web frameworks](#8-web-frameworks) | Django, FastAPI, Flask, API design | Serve and test a model through three web frameworks |
| [09. Snowflake](#9-snowflake-and-data-warehousing) | SQL, warehouses, ingestion, Python connector | Query and prepare warehouse data for a model |
| [10. Capstone](#10-capstone-project) | Requirements, architecture, testing, deployment | Ship an end-to-end AI application |

## Repository structure

```text
ai_engineering/
  data/                  # Dataset loading and preparation helpers
  machine_learning/      # Classical ML implementations
  deep_learning/         # Neural-network examples
  llm/                   # Prompting, retrieval, and LLM utilities
  evaluation/            # Metrics and experiment helpers
  api/                   # Model-serving examples
tests/                   # Automated tests
examples/                # Runnable end-to-end programs
  web/                   # Django, FastAPI, and Flask examples
  snowflake/             # Snowflake connector examples
```

## Setup

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
pytest
```

Create a minimal environment for the introductory examples with:

```bash
python -m pip install numpy pandas scikit-learn matplotlib pytest
```

Use PyTorch or TensorFlow only for the deep-learning modules. Add provider
SDKs and API keys only for the external-LLM examples.

## 1. Python foundations

Master these concepts before moving to AI libraries:

- Variables, built-in types, control flow, comprehensions, and exceptions
- Functions, `*args`, `**kwargs`, decorators, generators, and context managers
- Classes, dataclasses, inheritance, protocols, and typing
- Modules, virtual environments, package management, and logging
- Unit testing, debugging, profiling, and Git workflows

Recommended exercises:

1. Implement a text dataset loader.
2. Add validation with clear exceptions.
3. Save results to JSON and CSV.
4. Add unit tests for success and failure cases.

## 2. Math and data

The key concepts are vectors, matrices, dot products, derivatives, gradients,
probability, distributions, expectation, variance, and Bayes' theorem.

Practice:

- Use NumPy to perform vector and matrix operations.
- Use pandas to inspect, filter, group, and join datasets.
- Detect missing values, outliers, duplicates, and leakage.
- Visualize distributions and relationships.
- Establish a rule-based or statistical baseline before using ML.

## 3. Classical machine learning

Learn the complete workflow rather than memorizing library calls:

1. Define the target and evaluation metric.
2. Split data without leakage.
3. Preprocess categorical and numerical features.
4. Fit a baseline model.
5. Evaluate on held-out data.
6. Tune parameters and compare confidence intervals.
7. Explain and document the final model.

Common algorithms:

- Linear and logistic regression
- K-nearest neighbors
- Naive Bayes
- Decision trees and random forests
- Gradient boosting
- K-means and principal component analysis

## 4. Deep learning

Understand tensors, computational graphs, forward propagation,
backpropagation, optimizers, regularization, and training loops.

Start with a simple network and implement these concepts from scratch once:

- Dense and convolutional layers
- Activation functions
- Loss functions
- Mini-batch gradient descent
- Dropout and weight decay
- Batch normalization
- Learning-rate schedules

Then use PyTorch or TensorFlow for larger experiments.

## 5. Natural language processing

Study tokenization, n-grams, TF-IDF, word embeddings, attention,
encoder/decoder architectures, and pretrained transformers.

Build:

- Sentiment or intent classifier
- Semantic search program
- Text summarization pipeline
- Named-entity extraction workflow
- A custom tokenizer or vocabulary

## 6. LLM applications

Learn the foundations of reliable LLM systems:

- Prompt design and structured outputs
- Tool calling and function schemas
- Retrieval-augmented generation (RAG)
- Chunking, embeddings, and reranking
- Memory and conversation state
- Guardrails and human escalation
- Cost, latency, caching, and observability
- Offline and human evaluation

Never trust model output for authorization or irreversible actions. Validate
tool arguments, keep secrets outside prompts and source control, and require
human approval for destructive operations.

## 7. MLOps

Production machine learning includes more than model training:

- Reproducible environments and dependency locking
- Experiment and dataset versioning
- Automated tests and data validation
- Model packaging and versioning
- APIs and batch inference
- Metrics, drift detection, and alerting
- Rollback, shadow deployment, and A/B testing
- Access control, privacy, and audit logs

## 8. Web frameworks

The same model can be served through different Python frameworks. Start with
the examples in [`examples/web/`](examples/web/) and compare how each handles
routing, validation, errors, and application startup.

### Django

Learn projects and apps, URL routing, views, settings, middleware, models and
migrations, Django REST Framework, authentication, permissions, and the admin
site. Django is a good fit when an application needs an integrated web
framework, relational models, and built-in administrative features.

Run the starter project from the repository root:

```bash
python -m pip install django
python examples/web/django_project/manage.py runserver
```

Visit `http://127.0.0.1:8000/health/`. The project is configured for local
learning only; replace its development secret and settings before deployment.
Exercises: add a prediction view, validate its input, write a model test with
Django's test client, then persist prediction metadata using a migration.

### FastAPI

Learn path and query parameters, Pydantic request/response models, dependency
injection, async endpoints, exception handling, OpenAPI documentation, and
testing with `TestClient`. FastAPI is useful for typed APIs and automatically
generated API documentation.

```bash
python -m pip install fastapi uvicorn
uvicorn examples.web.fastapi_app:app --reload
```

Open `http://127.0.0.1:8000/docs` to explore the generated API. Exercise:
replace the illustrative prediction calculation with a loaded model and add
tests for valid and invalid requests.

### Flask

Learn routes, request/response handling, application factories, blueprints,
configuration, error handlers, extensions, and the Flask test client. Flask's
small core is useful for learning how to assemble a web application from
explicit components.

```bash
python -m pip install flask
flask --app examples.web.flask_app run --debug
```

Exercise: add input validation, a JSON error response, and a test for each
route. Do not enable debug mode on a publicly reachable production service.

## 9. Snowflake and data warehousing

Learn the difference between databases, schemas, tables, warehouses, roles,
and stages. Then practice:

- SQL filtering, joins, aggregation, window functions, and query plans
- Warehouses, compute cost, auto-suspend, and resource monitoring
- Role-based access control and least-privilege service identities
- Loading files with stages and `COPY INTO`
- Incremental ingestion, deduplication, and data quality checks
- Snowpark Python for transformations close to warehouse data
- Secure connection configuration and parameterized queries
- Preparing reproducible training and evaluation datasets from warehouse data

The [`examples/snowflake/`](examples/snowflake/) script connects using
environment variables and reads warehouse metadata. Install the optional
connector and set the variables for your account before running it:

```bash
python -m pip install snowflake-connector-python
export SNOWFLAKE_ACCOUNT="your-account-identifier"
export SNOWFLAKE_USER="your-user"
read -s -p "Snowflake password: " SNOWFLAKE_PASSWORD
export SNOWFLAKE_PASSWORD
echo
export SNOWFLAKE_WAREHOUSE="your-warehouse"
export SNOWFLAKE_DATABASE="your-database"
export SNOWFLAKE_SCHEMA="your-schema"
python examples/snowflake/inspect_warehouse.py
```

On Windows PowerShell, set each variable with `$env:NAME = "value"` and read
the password securely before assigning it. Keep credentials out of source
control and use your organization's approved authentication method for real
workloads. Exercises: read a small table with a parameterized query, transform
it into model features, and document the role and warehouse permissions the
job needs.

## 10. Capstone project

Choose one project and deliver it with tests and documentation:

- Customer-support Q&A assistant with source citations
- Document search and summarization service
- Fraud or churn prediction API
- Recommendation engine
- Manufacturing defect detector
- Resume-to-job matching system

Each project should include:

1. Problem statement and success metric
2. Dataset documentation and privacy analysis
3. Baseline and final model
4. Evaluation report
5. Reproducible training command
6. Containerized API or CLI
7. Monitoring and rollback plan
8. Limitations and ethical considerations

## How to contribute examples

Each implementation should contain:

- A short module docstring explaining the concept
- Small functions with clear inputs and outputs
- A runnable `main()` example
- Focused tests
- No hard-coded secrets or credentials
- A README or docstring describing assumptions and limitations

## Learning checklist

- [ ] Explain a core concept in your own words.
- [ ] Implement it once without a high-level library.
- [ ] Reimplement it with a standard AI library.
- [ ] Test normal and edge cases.
- [ ] Measure baseline and final performance.
- [ ] Record dataset, model, and metric limitations.
- [ ] Package it in a reproducible way.
- [ ] Serve it through a web API and document its request/response contract.
- [ ] Document data access, permissions, and warehouse cost when applicable.
- [ ] Share and review the implementation.