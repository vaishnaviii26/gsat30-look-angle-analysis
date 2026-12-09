# Satellite Orbit Propagation & Look-Angle Computation (GSAT-30)

A Satellite Communications mini-project analyzing geostationary orbital mechanics, antenna look angles, and signal propagation delay for **GSAT-30 ($83.0^\circ\text{E}$)** from a **Chennai Ground Station ($13.08^\circ\text{N}, 80.27^\circ\text{E}$)** using analytical Python modeling, live TLE tracking in **Gpredict**, and 3D orbital propagation in **NASA GMAT**.

---

## Project Overview

* **Target Spacecraft:**
  * **GSAT-30 (GEO):** Geostationary communications satellite at $83.0^\circ\text{E}$ longitude ($\approx 35,786\text{ km}$ altitude)
  * **ISS (LEO):** Tracked in Gpredict for comparative Low Earth Orbit pass behavior
* **Ground Station:** Chennai, Tamil Nadu, India ($13.08^\circ\text{N}$, $80.27^\circ\text{E}$)
* **Tools Used:** Python 3 (`math`), Gpredict (SGP4 / TLE real-time tracking), NASA GMAT (3D mission propagation)
* **Theoretical Reference:** *Satellite Communications* by Timothy Pratt & Charles Bostian (Chapters 2 & 3)

---

## Analytical Equations Implemented

1. **Orbital Velocity ($v$) & Sidereal Period ($T$):**
   $$v = \sqrt{\frac{\mu}{a}}, \quad T = 2\pi \sqrt{\frac{a^3}{\mu}}$$
   where $a = R_E + h$, $R_E = 6378.137\text{ km}$, $h = 35786.0\text{ km}$, and $\mu = 398600.4418\text{ km}^3/\text{s}^2$.

2. **Central Angle ($\gamma$), Slant Range ($d$), & Propagation Delay ($t_{\text{delay}}$):**
   $$\cos(\gamma) = \cos(\phi_e)\cos(\Delta L)$$
   $$d = \sqrt{R_E^2 + a^2 - 2 R_E a \cos(\gamma)}, \quad t_{\text{delay}} = \frac{d}{c}$$

3. **Ground Station Look Angles (Elevation $El$ & Azimuth $Az$):**
   $$El = \arctan\left(\frac{\cos(\gamma) - \frac{R_E}{a}}{\sin(\gamma)}\right)$$
   $$Az = 180^\circ - \text{atan2}\left(\sin(\Delta L), \tan(\phi_e)\right)$$

---

## Cross-Tool Validation Results (Chennai Ground Station)

| Parameter | Python Analytical Model | Gpredict (Live TLE / SGP4) | Absolute Difference |
| :--- | :---: | :---: | :---: |
| **Orbital Period** | $23\text{ hours } 56\text{ minutes}$ | $\sim 23\text{ hours } 56\text{ minutes}$ | — |
| **Orbital Velocity** | $3.0747\text{ km/s}$ | $3.0750\text{ km/s}$ | $0.0003\text{ km/s}$ |
| **Slant Range** | $35,988.71\text{ km}$ | — | — |
| **One-Way Signal Delay** | $120.05\text{ ms}$ | — | — |
| **Azimuth Angle** | $168.41^\circ$ | $167.76^\circ$ | $0.65^\circ$ |
| **Elevation Angle** | $74.30^\circ$ | $74.28^\circ$ | $0.02^\circ$ |

> **Why is there a $0.65^\circ$ Azimuth offset?**  
> The Python model assumes a spherical Earth and an ideal zero-inclination geostationary slot fixed at $83.0^\circ\text{E}$. Gpredict propagates live Two-Line Element (TLE) sets using the SGP4 perturbation model over an oblate WGS-84 Earth, capturing GSAT-30's slight orbital inclination and station-keeping drift.

---

## Repository Structure

```text
├── gsat30_chennai.py        # Python script for orbital mechanics, look angles & validation
├── Chennai_GEO.script    # NASA GMAT 3D orbit propagation mission script
├── screenshots/
│   ├── Gpredict_Out.png
│   ├── GMAT_Out1.png
│   ├── GMAT_Out2.png
│   └── Py_Out.png
└── README.md