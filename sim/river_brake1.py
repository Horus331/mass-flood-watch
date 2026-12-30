"""RIVER_BRAKE1 step 1 (30 Dec 2026): straight 40 m river on a 20 m grid, walls beside it, n 0.035, slope 0.0005, 110 m3/s, 4 h; flow carried at 2 km and depth against Manning, for the river in line with the grid and at 20 and 45 degrees, with sim/solver.py theta 0.7 (q-centred, used by w4_flood_gpu.py when PHYS >= 2) and theta 1.0.
Result 30 Dec 01:2xZ: in line 100 % at both; at 20 degrees 62 % (depth 4.53 m) with theta 0.7 against 100 % (2.82 m) with 1.0; at 45 degrees 52 % (4.68 m) against 100 % (2.57 m); Manning 2.40 m.
The live engine (LISFLOOD-FP 8.2, sim/colab/w9_lisflood.py) runs its default theta 1.0 (tools/lisflood_src/lisflood.cpp line 184, cuda compute_q.cu line 29; LF_THETA unset in forecast.yml, forecast_d3.slurm and run_storm.slurm), so this brake is not in the live forecast, the District run or D10."""
import sys, math, numpy as np
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import solver as S
def run(width, Q, slope, ang, theta, hours=4.0, dx=20.0, n=0.035, L=5000.0):
    a = math.radians(ang); nxp = int((L*math.cos(a)+400)/dx); nyp = int((L*math.sin(a)+width+400)/dx)
    yy, xx = np.mgrid[0:nyp, 0:nxp]; X = xx*dx+dx/2-200; Y = yy*dx+dx/2-200-width/2
    s = X*math.cos(a)+Y*math.sin(a); d = -X*math.sin(a)+Y*math.cos(a)
    river = (np.abs(d) <= width/2) & (s > -100) & (s < L+100)
    z = 100.0 - slope*s; z = np.where(river, z, z+5.0).astype(np.float32)
    sim = S.LocalInertial(z, dx, n, theta=theta)
    src = np.zeros_like(z); inl = river & (s < 60); src[inl] = Q/(inl.sum()*dx*dx)
    sink = river & (s > L); sim.sink = sink
    t = 0.0
    while t < hours*3600:
        dt = min(sim.stable_dt(), 5.0); sim.step(dt, source=src); t += dt
    # flow across the line perpendicular to the river at s = 2000 m: sum qx across column x nearest that point
    x0 = 2000*math.cos(a); j = int(round((x0+200-dx/2)/dx)); qcol = float(np.sum(sim.qx[:, j]))*dx
    hd = float(np.max(sim.h[(np.abs(s-2000) < dx) & river]))
    hn = ((Q*n)/(width*math.sqrt(slope)))**0.6
    return qcol/Q, hd, hn
for (w,Q,sl) in ((40,110,0.0005),):
    for ang in (0,20,45):
        for th in (0.7,1.0):
            r = run(w,Q,sl,ang,th); print(f'width {w} m, angle {ang}, theta {th}: flow share {100*r[0]:.0f} %, depth {r[1]:.2f} m, Manning {r[2]:.2f} m', flush=True)
