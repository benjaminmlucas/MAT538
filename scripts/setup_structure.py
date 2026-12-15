from pathlib import Path

# Core instructional material
parts = {
    "01_mathematical_foundations": {
        "title": "Part I — Mathematical Foundations of Learning",
        "chapters": [
            ("01_linear_regression", "Linear Regression in Matrix Form"),
            ("02_gradient_descent", "Gradient-Based Learning"),
            ("03_logistic_regression", "Logistic Regression"),
            ("04_computational_graphs", "Computational Graphs and Differentiation"),
        ],
    },
    "02_deep_neural_networks": {
        "title": "Part II — Foundations of Deep Neural Networks",
        "chapters": [
            ("05_neural_networks", "From Regression to Neural Networks"),
            ("06_forward_propagation", "Forward Propagation and Activation Functions"),
            ("07_loss_functions", "Loss Functions and Multiclass Classification"),
            ("08_backpropagation", "Backpropagation"),
            ("09_training", "Training Deep Neural Networks"),
        ],
    },
    "03_optimization": {
        "title": "Part III — Optimization, Regularization, and Hyperparameter Tuning",
        "chapters": [
            ("10_optimization_geometry", "The Geometry of Optimization"),
            ("11_adaptive_optimization", "Momentum and Adaptive Optimization"),
            ("12_stability_generalization", "Training Stability and Generalization"),
            ("13_hyperparameters", "Hyperparameters and Model Selection"),
        ],
    },
    "04_convolutional_networks": {
        "title": "Part IV — Convolutional Neural Networks",
        "chapters": [
            ("14_convolution", "The Mathematics of Convolution"),
            ("15_convolutional_layers", "Convolutional Layers and Spatial Representations"),
            ("16_cnn_backpropagation", "Forward and Backward Propagation in CNNs"),
            ("17_cnn_architectures", "Deep Convolutional Architectures"),
        ],
    },
    "05_recurrent_networks": {
        "title": "Part V — Recurrent Neural Networks and Sequence Modeling",
        "chapters": [
            ("18_recurrent_networks", "Recurrent Neural Networks"),
            ("19_backpropagation_through_time", "Backpropagation Through Time"),
            ("20_lstm", "Long Short-Term Memory Networks"),
        ],
    },
    "06_transformers": {
        "title": "Part VI — Attention Mechanisms and Transformers",
        "chapters": [
            ("21_attention", "The Mathematics of Attention"),
            ("22_multihead_attention", "Multi-Head Attention"),
            ("23_transformer_architecture", "The Transformer Architecture"),
            ("24_learning_with_transformers", "Learning with Transformers"),
        ],
    },
}

# Independent mathematical extensions
extensions = [
    ("A_gradient_descent_convergence", "Convergence of Gradient Descent"),
    ("B_logistic_regression_convexity", "Convexity and the Logistic Regression Objective"),
    ("C_universal_approximation", "The Universal Approximation Theorem"),
    ("D_automatic_differentiation", "Backpropagation as Reverse-Mode Automatic Differentiation"),
    ("E_sgd_convergence", "Convergence of Stochastic Gradient Descent"),
    ("F_generalization_theory", "Generalization and Statistical Learning Theory"),
    ("G_convolution_equivariance", "Convolution, Linear Operators and Equivariance"),
    ("H_recurrent_dynamical_systems", "Recurrent Networks as Dynamical Systems"),
    ("I_attention_equivariance", "Permutation Equivariance of Self-Attention"),
]

# Track created files
created = []

def write_page(path, content):
    """Create a page without overwriting existing content."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    if not path.exists():
        path.write_text(content, encoding="utf-8")
        created.append(path)

# Create core parts and chapters
for folder, part in parts.items():

    write_page(
        Path(folder) / "index.md",
        f"# {part['title']}\n\n"
        "An introduction to the topics covered in this part.\n"
    )

    for filename, title in part["chapters"]:
        number = int(filename.split("_")[0])

        write_page(
            Path(folder) / f"{filename}.md",
            f"# {number}. {title}\n\n"
            "Chapter content forthcoming.\n"
        )

# Create mathematical extensions
extension_folder = Path("07_mathematical_extensions")

write_page(
    extension_folder / "index.md",
    "# Part VII — Mathematical Extensions: Theory and Proofs\n\n"
    "These supplementary chapters explore rigorous mathematical "
    "results and connections to other areas of graduate mathematics. "
    "They are intended for independent study.\n"
)

for filename, title in extensions:
    letter = filename.split("_")[0]

    write_page(
        extension_folder / f"{filename}.md",
        f"# Extension {letter} — {title}\n\n"
        "Mathematical extension forthcoming.\n"
    )

# Create tutorials
write_page(
    "tutorials/index.md",
    "# Tutorials\n\n"
    "Mathematical and computational activities supporting "
    "the core instructional material.\n"
)

tutorial_topics = [
    "Linear Regression and Gradient Descent",
    "Logistic Regression and Computational Graphs",
    "Neural Networks and Forward Propagation",
    "Activation Functions, Softmax and Loss Functions",
    "Backpropagation and Neural Network Training",
    "Optimization Algorithms",
    "Regularization and Hyperparameters",
    "Convolution and Pooling",
    "Convolutional Neural Networks",
    "Recurrent Neural Networks",
    "LSTMs and Introduction to Attention",
    "Multi-Head Attention and Transformers",
]

for number, title in enumerate(tutorial_topics, start=1):
    write_page(
        f"tutorials/{number:02d}_tutorial.md",
        f"# Tutorial {number} — {title}\n\n"
        "Tutorial activities forthcoming.\n"
    )

# Create mathematical and computational appendices
appendices = [
    ("mathematical_notation", "Mathematical Notation"),
    ("linear_algebra", "Linear Algebra"),
    ("matrix_calculus", "Matrix Calculus"),
    ("probability", "Probability and Statistics"),
    ("numerical_stability", "Numerical Stability"),
    ("numpy_reference", "NumPy Reference"),
    ("pytorch_reference", "PyTorch Reference"),
    ("environment_setup", "Python Environment Setup"),
]

write_page(
    "appendices/index.md",
    "# Mathematical and Computational Reference\n\n"
    "Supplementary reference material for MAT538.\n"
)

for filename, title in appendices:
    write_page(
        Path("appendices") / f"{filename}.md",
        f"# {title}\n\nReference material forthcoming.\n"
    )

# Create final project pages
write_page(
    "project/index.md",
    "# Final Project\n\nFinal project information forthcoming.\n"
)

write_page(
    "project/guidelines.md",
    "# Project Guidelines\n\nProject guidelines forthcoming.\n"
)

write_page(
    "project/suggested_topics.md",
    "# Suggested Project Topics\n\nSuggested topics forthcoming.\n"
)

# Create supporting directories
for folder in ["data", "images", "scripts"]:
    Path(folder).mkdir(exist_ok=True)
    Path(folder, ".gitkeep").touch(exist_ok=True)

# Create repository README
write_page(
    "README.md",
    "# MAT538 — Mathematical Foundations of Deep Learning\n\n"
    "An online graduate mathematics textbook developed using "
    "MyST and Jupyter Book.\n\n"
    "## Teaching philosophy\n\n"
    "Derive it mathematically → Calculate it by hand → "
    "Implement it from scratch → Implement it using PyTorch → "
    "Experiment with it.\n"
)

# Report results
print("\nMAT538 textbook structure created successfully.\n")

for path in created:
    print(f"Created: {path}")

print(f"\nTotal new files created: {len(created)}")
print("Existing content has not been overwritten.")
