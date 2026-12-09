import math

#Constants & Orbital Mechanics (Period & Velocity)

MU = 398600.4418 #Earth's Gravitational parameter
R_E = 6378.137 #Earth's mean radius
h = 35786.0 #GSAT-30 geostationary altitude

a = (R_E + h)#Semi-major axis (orbital radius)
v = math.sqrt(MU/a) #orbital velocity
T = 2*math.pi*math.sqrt(a**3/MU) #Orbital period in sec

hours = int(T // 3600)
remaining_seconds = T % 3600
minutes = int(remaining_seconds // 60)

print(f"Orbital Velocity: {v:.4f} km/s")
print(f"Orbital Period: {hours} hours {minutes} minutes")

#Ground Station Geometry & Look Angles

C = 299792.458 #Speed of light

#Chennai Ground Station coordinates:

lat_gs = 13.08 #degrees North
lon_gs = 80.27 #degrees East

#GSAT-30 Sub-Satellite longtitude:

lon_sat = 83.0 #degrees East

#Radian Conversions:

phi_e = math.radians(lat_gs) #Ground Station latitude
delta_L = math.radians(lon_sat - lon_gs) #Longtitude Difference

#Center angle (gamma)

cos_gamma = math.cos(phi_e) * math.cos(delta_L)
gamma = math.acos(cos_gamma)

#Slant range (d) & delay

d = math.sqrt(R_E**2 + a**2 - 2 * R_E *a* cos_gamma)
delay_ms = (d/C) * 1000

#Elevation & Azimuth

el = math.degrees(math.atan((cos_gamma - (R_E / a))/math.sin(gamma)))
alpha = math.degrees(math.atan2(math.sin(delta_L),math.tan(phi_e)))
az = 180.0 - alpha

print(f"Slant Range:~{d:.2f}km")
print(f"Delay:~{delay_ms:.2f}ms")
print(f"Azimuth:~{az:.2f}deg")
print(f"Elevation:~{el:.2f}deg")

#Gpredict Values

v_gpredict = 3.075
az_gpredict = 167.76
el_gpredict = 74.28

#Difference

v_diff = abs(v - v_gpredict)
az_diff = abs(az - az_gpredict)
el_diff = abs(el - el_gpredict)

print("\n--- Validation: Python vs. Gpredict (Chennai) ---\n")
print(f"Velocity  | Python: {v:.4f} km/s | Gpredict: {v_gpredict:.4f} km/s | Diff: {v_diff:.4f} km/s")
print(f"Azimuth  | Python: {az:.4f} deg | Gpredict: {az_gpredict:.4f} deg | Diff: {az_diff:.4f} deg")
print(f"Elevation  | Python: {el:.4f} deg | Gpredict: {el_gpredict:.4f} deg | Diff: {el_diff:.4f} deg")



