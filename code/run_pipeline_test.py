# -*- coding: utf-8 -*-
"""End-to-end test of steps 2–3 on SYNTHETIC data (no real observations). Run: python code/run_pipeline_test.py"""
import os, runpy, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); os.chdir(ROOT); sys.path.insert(0, HERE)
T = "test_outputs"
sys.argv = ["", f"{T}/firm_year_SYNTHETIC.csv"]; runpy.run_path(f"{HERE}/make_synthetic_panel.py", run_name="__main__")
sys.argv = ["", f"{T}/firm_year_SYNTHETIC.csv", f"{T}/panel_SYNTHETIC.csv"]; runpy.run_path(f"{HERE}/compute_measures.py", run_name="__main__")
sys.argv = ["", f"{T}/panel_SYNTHETIC.csv", f"{T}/results_SYNTHETIC"]; runpy.run_path(f"{HERE}/estimate_panel.py", run_name="__main__")
print("pipeline test passed (synthetic data; coefficients are meaningless)")
