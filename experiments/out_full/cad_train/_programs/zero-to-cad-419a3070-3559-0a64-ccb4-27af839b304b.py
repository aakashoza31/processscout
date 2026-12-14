import sand3d as s3d
BASE_DIAMETER = 8.0
SHAFT_DIAMETER = 4.0
TIP_DIAMETER = 2.0
TOTAL_LENGTH = 80.0
SECTION_COUNT = 12
FILLET_RADIUS = 0.5
VENT_HOLE_DIAMETER = 1.0
VENT_HOLE_Z = TOTAL_LENGTH * 0.4
BASE_RADIUS = BASE_DIAMETER / 2
SHAFT_RADIUS = SHAFT_DIAMETER / 2
TIP_RADIUS = TIP_DIAMETER / 2
SECTION_HEIGHT = TOTAL_LENGTH / SECTION_COUNT
# Radius stations: source's straight taper from base to shaft, then shaft to tip.
CONTROL_RADII = [BASE_RADIUS, 3.33, 2.67, SHAFT_RADIUS, 1.86, 1.71, 1.57, 1.43, 1.29, 1.14, 1.00, 0.86, TIP_RADIUS]
def loft_radius(z):
    section = min(int(z / SECTION_HEIGHT), SECTION_COUNT - 1)
    t = (z - section * SECTION_HEIGHT) / SECTION_HEIGHT
    p0 = CONTROL_RADII[max(section - 1, 0)]
    p1 = CONTROL_RADII[section]
    p2 = CONTROL_RADII[section + 1]
    p3 = CONTROL_RADII[min(section + 2, SECTION_COUNT)]
    return 0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t * t * t)
# Axial profile samples follow the source's smooth loft taper and rounded ends.
AXIAL_PROFILE = [(BASE_RADIUS, 0), (BASE_RADIUS, FILLET_RADIUS), (loft_radius(10), 10), (loft_radius(20), 20), (loft_radius(30), 30), (loft_radius(40), 40), (loft_radius(50), 50), (loft_radius(60), 60), (loft_radius(70), 70), (loft_radius(79.5), 79.5), (0, TOTAL_LENGTH), (0, 0)]
needle = s3d.revolve("Needle", AXIAL_PROFILE)
vent = s3d.cylinder("VentCutter", VENT_HOLE_DIAMETER, SHAFT_DIAMETER)
vent = s3d.at(vent, x=0, z=VENT_HOLE_Z, ry=90)
s3d.cut(needle, vent)
