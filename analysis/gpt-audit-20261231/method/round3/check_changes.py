"""Check only the algebra changed in round 3, using synthetic positive definite matrices."""
import numpy as np

rng = np.random.default_rng(5216)
errors = []
for n in (1, 3, 9, 24):
    for _ in range(12):
        K = rng.normal(size=(n+2, n+2))
        K = K @ K.T + .5*np.eye(n+2)
        S, C, S0 = K[:n,:n], K[:n,n:], K[n:,n:]
        B, D0 = rng.normal(size=(n,8)), rng.normal(size=(2,8))
        f, r = rng.normal(size=8), rng.normal(size=n)
        A = rng.normal(size=(8,8))
        J0 = A @ A.T + np.eye(8)
        J = J0.copy()
        b = np.zeros(8)
        W = np.linalg.solve(np.linalg.cholesky(S), np.column_stack((B,r)))
        for row in W:
            J += np.outer(row[:-1],row[:-1])
            b += row[:-1]*row[-1]
        G = np.linalg.solve(S,C).T
        D, c, V = D0-G@B, G@r, S0-G@C
        pairs = [(J, J0 + B.T@np.linalg.solve(S,B)),
                 (b, B.T@np.linalg.solve(S,r)),
                 (D@f+c, D0@f+C.T@np.linalg.solve(S,r-B@f)),
                 (V, S0-C.T@np.linalg.solve(S,C))]
        errors.extend(np.max(abs(l-rhs)) for l,rhs in pairs)

q = np.array([.6, 2., 4., .5, 1.])
b = np.array([-.3, .2, -.4, 0., -.1])
zq = np.array([.1, .45, .1, 0., .3])
zs = -b/q
u = 2*zs-zq
gradient = q*((zq+u)/2)+b
assert np.all(q/2>0)
assert np.allclose((zq+u)/2,zs)
assert max(errors)<1e-11 and np.max(abs(gradient))<1e-12
print("48 synthetic cases, max information or conditional-moment difference",max(errors))
print("5 scalar cases, max absolute derivative at optimum",np.max(abs(gradient)))
print("one-step gain from (29)",1-np.exp(-.020/.4035),"fixed fraction in (30)",.5)
