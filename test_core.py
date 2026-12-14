import sys, os, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from synth import make_recording, to_csv
from satr_core.csv_validation import validate_csv, load_normalized, detect_mapping
from satr_core.detector import detect, validate_params
from satr_core.experiment import run_experiment
from satr_core.metrics import binary_metrics, roc_auc
from satr_core.rbac import has_permission, ROLE_PERMISSIONS
from satr_core.signal import lowpass, downsample, add_magnitudes


class CsvValidation(unittest.TestCase):
    def test_valid_file_accepted_and_rate_measured(self):
        r = validate_csv(to_csv(make_recording()), expected_rate_hz=100)
        self.assertEqual(r["status"], "ACCEPTED", r["issues"])
        self.assertAlmostEqual(r["stats"]["sampling_rate_hz"], 100, delta=0.5)
        self.assertTrue(r["stats"]["has_labels"])

    def test_empty_and_garbage_rejected(self):
        self.assertEqual(validate_csv(b"")["status"], "REJECTED")
        self.assertEqual(validate_csv(b"a,b\n1,2\n")["issues"][0]["code"], "REQUIRED_COLUMNS_MISSING")

    def test_missing_column_rejected(self):
        df = make_recording().drop(columns=["gz_dps"])
        r = validate_csv(to_csv(df))
        self.assertEqual(r["status"], "REJECTED")
        self.assertIn("gz", r["issues"][0]["message"])

    def test_backwards_timestamps_rejected(self):
        df = make_recording(); df.loc[50, "timestamp_ms"] = 0
        r = validate_csv(to_csv(df))
        self.assertEqual(r["status"], "REJECTED")
        self.assertTrue(any(i["code"] == "TIMESTAMPS_NOT_MONOTONIC" for i in r["issues"]))

    def test_few_missing_values_warn_many_reject(self):
        df = make_recording(); df.loc[3, "ax_g"] = np.nan
        self.assertEqual(validate_csv(to_csv(df))["status"], "ACCEPTED_WITH_WARNINGS")
        df.loc[:400, "ay_g"] = np.nan
        self.assertEqual(validate_csv(to_csv(df))["status"], "REJECTED")

    def test_duplicates_and_rate_mismatch_warn(self):
        import pandas as pd
        df = make_recording(); df = pd.concat([df, df.iloc[[5]]])
        r = validate_csv(to_csv(df), expected_rate_hz=50)
        codes = {i["code"] for i in r["issues"]}
        self.assertIn("DUPLICATE_ROWS", codes); self.assertIn("SAMPLING_RATE_MISMATCH", codes)

    def test_unit_conversion_and_range_warning(self):
        df = make_recording(); df[["ax_g", "ay_g", "az_g"]] *= 9.80665   # m/s2 declared correctly
        self.assertNotIn("ACCEL_OUT_OF_RANGE", {i["code"] for i in validate_csv(to_csv(df), accel_unit="m/s2")["issues"]})
        # wrong declaration (data in m/s2 but declared g) is flagged
        self.assertIn("ACCEL_OUT_OF_RANGE", {i["code"] for i in validate_csv(to_csv(df), accel_unit="g")["issues"]})

    def test_custom_mapping_and_no_labels(self):
        df = make_recording(labels=False).rename(columns={"ax_g": "A1", "ay_g": "A2", "az_g": "A3"})
        self.assertEqual(validate_csv(to_csv(df))["status"], "REJECTED")
        m = {"ax": "A1", "ay": "A2", "az": "A3"}
        r = validate_csv(to_csv(df), mapping=m)
        self.assertEqual(r["status"], "ACCEPTED"); self.assertFalse(r["stats"]["has_labels"])

    def test_invalid_unit(self):
        self.assertEqual(validate_csv(to_csv(make_recording()), accel_unit="furlong")["status"], "REJECTED")


class Detector(unittest.TestCase):
    def setUp(self):
        raw = to_csv(make_recording(impact_at=(5.0, 14.0)))
        rep = validate_csv(raw)
        self.df = load_normalized(raw, rep["stats"]["mapping"])

    def test_detects_both_impacts_and_no_false_alarm_on_quiet(self):
        res = detect(self.df)
        self.assertEqual(len(res["events"]), 2)
        quiet = load_normalized(to_csv(make_recording(impact_at=())), detect_mapping(list(make_recording().columns)))
        self.assertEqual(detect(quiet)["events"], [])

    def test_param_validation(self):
        with self.assertRaises(ValueError): validate_params({"nope": 1})
        with self.assertRaises(ValueError): validate_params({"impact_smv_g": 99})
        with self.assertRaises(ValueError): validate_params({"window_s": 1, "step_s": 2})

    def test_lowpass_and_downsample(self):
        f = lowpass(self.df, 10, 100)
        self.assertEqual(len(f), len(self.df))
        self.assertLessEqual(len(downsample(self.df, 100)), 100)
        with self.assertRaises(ValueError): lowpass(self.df, 60, 100)


class Experiment(unittest.TestCase):
    def test_metrics_with_labels(self):
        raw = to_csv(make_recording(impact_at=(5.0, 14.0)))
        df = load_normalized(raw, validate_csv(raw)["stats"]["mapping"])
        out = run_experiment(df, {}, positive_labels=["1"])
        self.assertEqual(out["metrics_status"], "AVAILABLE")
        m = out["metrics"]
        # Window-level labels: boundary windows overlapping an event but missing the dip or the impact
        # are legitimate FNs for a dip-then-impact rule, so recall < 1 by design.
        self.assertEqual(m["confusion"]["fp"], 0)
        self.assertEqual(m["confusion"]["tp"], 4)            # 2 windows per labelled event
        self.assertEqual(len(out["events"]), 2)              # event-level: both events found
        self.assertAlmostEqual(m["recall"], 0.5)
        self.assertIsNotNone(m["roc_auc"])

    def test_metrics_unavailable_without_labels_or_positive_class(self):
        raw = to_csv(make_recording(labels=False))
        df = load_normalized(raw, validate_csv(raw)["stats"]["mapping"])
        o = run_experiment(df, {}, positive_labels=["1"])
        self.assertEqual(o["metrics_status"], "UNAVAILABLE"); self.assertIsNone(o["metrics"])
        raw = to_csv(make_recording(impact_at=()))
        df = load_normalized(raw, validate_csv(raw)["stats"]["mapping"])
        self.assertEqual(run_experiment(df, {}, positive_labels=["1"])["metrics_status"], "UNAVAILABLE")


class Metrics(unittest.TestCase):
    def test_known_confusion(self):
        m = binary_metrics([1, 1, 1, 0, 0, 0, 0, 0], [1, 1, 0, 1, 0, 0, 0, 0])
        self.assertEqual(m["confusion"], {"tp": 2, "fp": 1, "tn": 4, "fn": 1})
        self.assertAlmostEqual(m["precision"], 2 / 3); self.assertAlmostEqual(m["recall"], 2 / 3)
        self.assertAlmostEqual(m["specificity"], 0.8); self.assertAlmostEqual(m["false_positive_rate"], 0.2)
        self.assertAlmostEqual(m["accuracy"], 6 / 8)

    def test_undefined_values_are_none(self):
        m = binary_metrics([0, 0, 0], [0, 0, 0])
        self.assertIsNone(m["precision"]); self.assertIsNone(m["recall"]); self.assertIsNone(m["f1"])

    def test_auc(self):
        self.assertEqual(roc_auc([0, 0, 1, 1], [0.1, 0.2, 0.8, 0.9]), 1.0)
        self.assertEqual(roc_auc([0, 0, 1, 1], [0.9, 0.8, 0.2, 0.1]), 0.0)
        self.assertAlmostEqual(roc_auc([0, 1, 0, 1], [0.5, 0.5, 0.5, 0.5]), 0.5)
        self.assertIsNone(roc_auc([1, 1], [0.1, 0.2]))
        with self.assertRaises(ValueError): binary_metrics([], [])


class Rbac(unittest.TestCase):
    def test_matrix(self):
        self.assertTrue(has_permission("customer", "devices:register"))
        self.assertFalse(has_permission("customer", "datasets:write"))
        self.assertFalse(has_permission("caregiver", "telemetry:read_own"))
        self.assertTrue(has_permission("ml_engineer", "experiments:run"))
        self.assertFalse(has_permission("administrator", "users:manage"))
        self.assertTrue(has_permission("super_admin", "users:manage"))
        self.assertFalse(has_permission("ghost", "products:read"))


class SafetyBoundary(unittest.TestCase):
    """Static guard: no source file may define an actuation pathway."""
    FORBIDDEN = ("inflate", "deploy_airbag", "fire_cartridge", "pump_on", "valve_open", "actuate", "/inflation")

    def test_no_actuation_terms_in_code(self):
        root = os.path.dirname(os.path.dirname(__file__))
        hits = []
        for base in ("app", "satr_core", "scripts"):
            for dp, _, fns in os.walk(os.path.join(root, base)):
                for fn in fns:
                    if fn.endswith(".py"):
                        with open(os.path.join(dp, fn), encoding="utf8") as fh:
                            src = fh.read().lower()
                        hits += [(fn, t) for t in self.FORBIDDEN if t in src]
        self.assertEqual(hits, [])


if __name__ == "__main__":
    unittest.main()
