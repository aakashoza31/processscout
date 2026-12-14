import sand3d as s3d

OUTER_DIAMETER = 30.0
WALL_THICKNESS = 2.0
TOTAL_LENGTH = 80.0
CORRUGATION_AMPLITUDE = 2.0
CORRUGATION_WAVELENGTH = 10.0
FILLET_RADIUS = 0.5
END_FITTING_LENGTH = 8.0
MOUNTING_HOLE_DIA = 4.0

outer_radius_base = OUTER_DIAMETER / 2
inner_radius = outer_radius_base - WALL_THICKNESS
fitting_radius = outer_radius_base + CORRUGATION_AMPLITUDE
peak_radius = outer_radius_base + CORRUGATION_AMPLITUDE
trough_radius = inner_radius + 0.1
profile = [(fitting_radius, 0), (fitting_radius, END_FITTING_LENGTH), (peak_radius, 10), (trough_radius, 15), (peak_radius, 20), (trough_radius, 25), (peak_radius, 30), (trough_radius, 35), (peak_radius, 40), (trough_radius, 45), (peak_radius, 50), (trough_radius, 55), (peak_radius, 60), (trough_radius, 65), (peak_radius, 70), (fitting_radius, 72), (fitting_radius, TOTAL_LENGTH), (inner_radius, TOTAL_LENGTH), (inner_radius, 72), (inner_radius, END_FITTING_LENGTH), (inner_radius, 0)]
body = s3d.revolve("corrugated fitting", profile)
s3d.soften(body, FILLET_RADIUS, angle=15)