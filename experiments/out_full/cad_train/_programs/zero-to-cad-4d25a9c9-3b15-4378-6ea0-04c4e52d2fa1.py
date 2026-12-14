import sand3d as s3d

GEAR_OUTER_DIA = 80.0
GEAR_ROOT_DIA = 60.0
GEAR_WIDTH = 20.0
TOOTH_COUNT = 30
HELIX_ANGLE_DEG = 20.0
SHAFT_BASE_DIA = 30.0
SHAFT_TOP_DIA = 20.0
SHAFT_LENGTH = 40.0
BORE_DIA = 8.0
CHAMFER_SIZE = 1.0
WEB_THICKNESS = 3.0

gear = s3d.at(s3d.cylinder("Gear", GEAR_OUTER_DIA, GEAR_WIDTH), z=SHAFT_LENGTH)
s3d.chamfer(gear, CHAMFER_SIZE, edges="top bottom", angle=30.0)
s3d.hole(gear, BORE_DIA)
shaft = s3d.cone("Tapered shaft", SHAFT_TOP_DIA, SHAFT_LENGTH, d2=SHAFT_BASE_DIA)
s3d.join(gear, shaft)

# One radial gap profile, with its inner and outer radii and narrow half-widths.
GAP_PROFILE_POINTS = [(30.0, -0.08), (34.5, -0.09), (34.5, 0.09), (30.0, 0.08)]
slot = s3d.at(s3d.extrude("Tooth gap", s3d.poly(GAP_PROFILE_POINTS), GEAR_WIDTH), z=SHAFT_LENGTH)
s3d.cut(gear, s3d.at(slot, on=s3d.ring(TOOTH_COUNT, 0)))