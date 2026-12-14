import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 6.0
CHAMFER_SIZE = 1.0
STAR_OUTER_RADIUS = 20.0
STAR_INNER_RADIUS = 10.0
HOLE_DIAMETER = 6.0
HOLE_CLEARANCE_RADIUS = 30.0
NUM_CLEARANCE_HOLES = 8
RIB_MARGIN = 5.0
RIB_HEIGHT = 2.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 4.0

base = s3d.extrude("Parametric_Plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_SIZE), PLATE_THICKNESS)
# Alternating outer and inner vertices of the ten-point star, listed clockwise around the outline.
star_profile = s3d.poly([(20, 0), (8.09, 5.88), (6.18, 19.02), (-3.09, 9.51), (-16.18, 11.76), (-10, 0), (-16.18, -11.76), (-3.09, -9.51), (6.18, -19.02), (8.09, -5.88)])
star_tool = s3d.extrude("star cutter", star_profile, PLATE_THICKNESS)
s3d.cut(base, star_tool)
s3d.hole(base, HOLE_DIAMETER, on=s3d.ring(NUM_CLEARANCE_HOLES, HOLE_CLEARANCE_RADIUS))
rib = s3d.at(s3d.box("rib", PLATE_WIDTH - 2 * RIB_MARGIN, PLATE_DEPTH - 2 * RIB_MARGIN, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(base, rib)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(base, boss)
