from pathlib import Path
import nbformat as nbf

# Textbook content directories
directories = [
    "01_mathematical_foundations",
    "02_deep_neural_networks",
    "03_optimization",
    "04_convolutional_networks",
    "05_recurrent_networks",
    "06_transformers",
    "07_mathematical_extensions",
    "appendices",
    "project",
]

# Include the main textbook landing page
files = [Path("index.md")]

# Collect Markdown files from the content directories
for directory in directories:
    files.extend(sorted(Path(directory).rglob("*.md")))

converted = 0

for path in files:

    if not path.exists():
        continue

    output_path = path.with_suffix(".ipynb")

    # Do not overwrite existing notebooks
    if output_path.exists():
        print(f"Skipped: {output_path} already exists")
        continue

    # Read existing Markdown content
    content = path.read_text(encoding="utf-8")

    # Create a Jupyter notebook
    notebook = nbf.v4.new_notebook()

    notebook.cells = [
        nbf.v4.new_markdown_cell(content)
    ]

    # Configure the MAT538 kernel
    notebook.metadata = {
        "kernelspec": {
            "display_name": "Python (MAT538)",
            "language": "python",
            "name": "mat538"
        },
        "language_info": {
            "name": "python"
        }
    }

    # Validate and write the notebook
    nbf.validate(notebook)
    nbf.write(notebook, output_path)

    # Remove the original Markdown file
    # only after successful conversion
    path.unlink()

    converted += 1
    print(f"Converted: {path} -> {output_path}")

print(f"\nSuccessfully converted {converted} files.")
