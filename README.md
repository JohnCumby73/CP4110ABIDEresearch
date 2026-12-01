(# for headers, ` for code snippets, - for bullet points).

# How to Get the Data
Run the `installABIDE.py` file. It will create a directory `abide_data` which will contain the data. 

# Which Libraries and Which Versions of Them to Install.
The following libraries are used:
- `nilearn version 0.14.1`
- `pyriemann version 0.12`
- `scikit-learn version 1.9.1`
- `pandas version 3.1.1`
- `numpy version 2.5.5`
- `matplotlib version 3.11.2`
- `seaborn version 0.13.2`
- `ipykernel version 7.4.0`

Run the command `pip install nilearn pyriemann scikit-learn pandas numpy matplotlib seaborn ipykernel` to install them.
Run the `installAndVersion.py` file to verify installations and check their versions.

# How to Reproduce the Results
To reproduce the results:
- Navigate to the `reproductionofKundaEtAl2023\fMRI-site-adaption` directory.
- Run `python run_model.py --cfg configs/run_default.yaml`.
