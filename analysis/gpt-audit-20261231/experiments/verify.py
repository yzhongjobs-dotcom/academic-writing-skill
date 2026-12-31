"""Run with Python 3 and NumPy. Argument = path to silc-gp at d4460b19. Reads only."""
from pathlib import Path
import csv, json, hashlib, sys
import numpy as np

root = Path(sys.argv[1])
fig = root / "manuscript/figures/inputs"
val = root / "independent-field-ilc/realtime-precision/validation"
meta = json.loads((fig/"paired_ten_pass.json").read_text())
assert meta["source_commit"] == "61ad2e44fa9dddc3e03fe0a3ab37898478a6e5ca"
runs = json.loads((val/"audited_run_summary.json").read_text())
R = {(r["group"],r["arm"]):r for r in runs}
streams = R["seed_a_10pass","half"]["paired_stream_hashes"]
assert meta["xia"]["streams"] == meta["proposed"]["streams"] == streams and len(streams)==10
rmse = lambda e: np.sqrt(np.mean(e**2))
rows = []
for name, digest in [
 ("xia","7bb8782ae62276e14cc141f412afaef97a0b2137a88de3ac6ea46b11a96e0848"),
 ("proposed","53d61ba76d1489798165201bddc20cd93b2eb76bd6362e698fb95d3d4ab7aeb6")]:
    file = fig/(name+".npz")
    assert hashlib.sha256(file.read_bytes()).hexdigest()==digest
    A = np.load(file,allow_pickle=False)["FZU"]
    assert A.shape == (10,3,15608)
    F,Z,U = A.transpose(1,0,2)
    e = F-5
    p = meta[name]["passes"]
    np.testing.assert_allclose([rmse(x) for x in e],[x["rmse"] for x in p],rtol=0,atol=1e-12)
    np.testing.assert_allclose(rmse(e),meta["pooled_rmse_N"][name],rtol=0,atol=1e-12)
    rows.append([rmse(e),rmse(e[1:]),rmse(e[0]),rmse(e[-1])])
    print(name, rows[-1], F.min(), F.max(), abs(e).max(), (F<=.2).sum(), (F<=0).sum(),
          p[-1]["position_limit_hits"],p[-1]["velocity_limit_hits"])
    print("first nonzero correction/displacement (0-based)", *[np.flatnonzero(abs(a[0])>1e-7)[:1] for a in (U,Z)])
print("reductions (%)",100*(1-np.divide(rows[1],rows[0])))
for k in ("rmse","seam","away"):
    assert all(b[k]<a[k] for a,b in zip(meta["xia"]["passes"],meta["proposed"]["passes"]))
with (val/"per_pass_metrics.csv").open() as inp:
    data=list(csv.DictReader(inp))
def values(g,a,k="rmse_N"):
    return np.array([float(x[k]) for x in data if x["group"]==g and x["arm"]==a])
for a in ["xia","entry","half_frozen","half_flat","reach","half"]:
    print(a,[values(g,a).round(4).tolist() for g in ["pair_a_2pass","pair_b_2pass","pair_a_pos2_stress","pair_a_tau120"]])
print("entry",rmse(values("seed_a_10pass","entry")))
print("stress",*[values("pair_a_pos2_stress","half",k+"_saturation_samples").sum() for k in ["position","velocity"]])
for key in [("seed_a_10pass","entry"),("seed_a_10pass","half"),("isolated_half_memory","half")]:
    r=R[key]
    print(key,r["service_p50_p95_p99_max_ms"],r["deadline_misses"],r["deadline_miss_denominator"])
with (val/"timing/timing_results.csv").open() as inp:
    for r in csv.DictReader(inp):
        print(*(r[k] for k in ["scenario","pass","complete","executed_ticks","rmse_N","stale_plans","fallback_ticks"]))
