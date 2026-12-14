import sand3d as s3d
import math

LEG_LENGTH = 80.0
LEG_WIDTH = 30.0
THICKNESS = 12.0
FILLET_RADIUS = 5.0
VERTICAL_HOLE_DIAMETER = 6.0
VERTICAL_HOLE_DEPTH = 30.0
VERTICAL_HOLE_OFFSET_FROM_TIP = 10.0
COUNTERSINK_HOLE_DIAMETER = 5.0
COUNTERSINK_DIAMETER = 9.0
COUNTERSINK_DEPTH = 3.0
COUNTERSINK_HOLE_SPACING = 20.0
COUNTERSINK_HOLE_COUNT = 3
RIB_WIDTH = 6.0
RIB_DEPTH = 5.0

profile = s3d.poly([(0, 0), (LEG_WIDTH, 0), (LEG_WIDTH, THICKNESS), (THICKNESS, THICKNESS), (THICKNESS, LEG_WIDTH), (0, LEG_WIDTH)])
part = s3d.extrude("L_bracket", profile, LEG_LENGTH)
s3d.soften(part, FILLET_RADIUS, angle=45)
profile_area = LEG_WIDTH * THICKNESS + THICKNESS * (LEG_WIDTH - THICKNESS)
profile_centroid = (LEG_WIDTH * THICKNESS * (LEG_WIDTH / 2) + THICKNESS * (LEG_WIDTH - THICKNESS) * (THICKNESS / 2)) / profile_area
rib_cut_depth = THICKNESS - 1.0
s3d.pocket(part, s3d.rect(RIB_WIDTH, RIB_DEPTH), depth=rib_cut_depth, on=s3d.Frame((profile_centroid, profile_centroid, 0), normal=(0, 0, -1)))
vertical_hole_y = LEG_WIDTH - VERTICAL_HOLE_OFFSET_FROM_TIP
vertical_hole_center_z = vertical_hole_y
s3d.hole(part, VERTICAL_HOLE_DIAMETER, depth=VERTICAL_HOLE_DEPTH, on=s3d.Frame((0, LEG_WIDTH, vertical_hole_center_z), normal=(0, 1, 0)))
hole_start = LEG_WIDTH - COUNTERSINK_HOLE_SPACING * (COUNTERSINK_HOLE_COUNT - 1) / 2
frames = s3d.grid(COUNTERSINK_HOLE_COUNT, 1, COUNTERSINK_HOLE_SPACING, on=s3d.Frame((THICKNESS, 0, hole_start), normal=(1, 0, 0)))
s3d.hole(part, COUNTERSINK_HOLE_DIAMETER, on=frames, cbore=(COUNTERSINK_DIAMETER, COUNTERSINK_DEPTH))
s3d.transform(part, x=-LEG_WIDTH / 2, y=-LEG_WIDTH / 2)