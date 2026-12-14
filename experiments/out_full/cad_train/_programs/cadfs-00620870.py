import sand3d as s3d

BASE_RADIUS = 20
BASE_HEIGHT = 5
UPPER_RADIUS = 17.85
UPPER_HEIGHT = 5
PEG_RADIUS = 1.55
PEG_FILLET = 1
# Rounded measured XY coordinates (mm) of the eight perimeter lug centres.
PEG_CENTERS = [(0, -20.12), (14.00, -14.22), (20.19, -0.19), (14.96, 13.25), (0.07, 19.93), (-13.87, 14.61), (-20.25, -0.19), (-13.96, -14.51)]

def lug(x, y):
    return s3d.at(s3d.cylinder("Perimeter lug", 2 * PEG_RADIUS, BASE_HEIGHT), x=x + 0.0317, y=y + 0.0968)

flange = s3d.at(s3d.cylinder("Flange", 2 * BASE_RADIUS, BASE_HEIGHT), x=0.0317, y=0.0968)
s3d.join(flange, [lug(x, y) for x, y in PEG_CENTERS])
boss = s3d.at(s3d.cylinder("Upper boss", 2 * UPPER_RADIUS, UPPER_HEIGHT), x=0.0317, y=0.0968, z=BASE_HEIGHT)
s3d.join(flange, boss)
s3d.fillet(flange, PEG_FILLET, edges="all")