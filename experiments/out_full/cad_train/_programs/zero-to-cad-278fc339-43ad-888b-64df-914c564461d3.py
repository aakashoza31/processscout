import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 8.0
OPENING_WIDTH = 40.0
OPENING_HEIGHT = 20.0
OPENING_CENTER_OFFSET_Y = 5.0
RIB_THICKNESS = 4.0
RIB_PROFILE_MARGIN = 5.0
PARABOLA_A = 0.004
CHAMFER_DISTANCE = 1.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET_X = 25.0
HOLE_OFFSET_Y = 15.0
PENETRATION = 0.01
BOTTOM_OFFSET = -0.5

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
opening = s3d.at(s3d.extrude("Opening cutter", s3d.ellipse(OPENING_WIDTH, OPENING_HEIGHT), 3 * PLATE_THICKNESS), y=OPENING_CENTER_OFFSET_Y, z=-PLATE_THICKNESS)
s3d.cut(plate, opening)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET_X, 2 * HOLE_OFFSET_Y))
# Equally spaced samples of the source's parabolic top edge, rounded to 0.01 mm.
RIB_PARABOLA_SAMPLES = [(-35.00, 4.90), (-26.25, 2.76), (-17.50, 1.23), (-8.75, 0.31), (0.00, 0.00), (8.75, 0.31), (17.50, 1.23), (26.25, 2.76), (35.00, 4.90)]
rib_profile = s3d.poly(RIB_PARABOLA_SAMPLES + [(35, BOTTOM_OFFSET), (-35, BOTTOM_OFFSET)])
rib = s3d.at(s3d.extrude("Rib", rib_profile, RIB_THICKNESS), z=PLATE_THICKNESS-PENETRATION)
s3d.join(plate, rib)
