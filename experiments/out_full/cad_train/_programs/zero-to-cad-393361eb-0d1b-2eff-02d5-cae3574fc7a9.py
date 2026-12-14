import sand3d as s3d
LENGTH = 60.0
WIDTH = 30.0
THICKNESS = 8.0
ROLL_RADIUS = 1.0
CHAMFER_DEPTH = 0.8
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
HOLE_OFFSET_Y = 0.0
RIB_HEIGHT = 2.0
RIB_THICKNESS = 2.0
RIB_OFFSET = -15.0
RIB_OFFSET2 = 15.0
RIB_LENGTH = WIDTH - 2 * ROLL_RADIUS
RIB_OVERLAP = CHAMFER_DEPTH / 10
base = s3d.extrude("BasePlate", s3d.rect(LENGTH, WIDTH, r=ROLL_RADIUS), THICKNESS)
s3d.chamfer(base, CHAMFER_DEPTH, edges="bottom")
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(3, 1, HOLE_SPACING).move(y=HOLE_OFFSET_Y))
rib_depth = RIB_HEIGHT + RIB_OVERLAP
rib = s3d.extrude("rib", s3d.rect(RIB_THICKNESS, RIB_LENGTH), rib_depth)
rib = s3d.at(rib, z=THICKNESS - RIB_OVERLAP)
ribs = s3d.at(rib, on=[s3d.Frame((RIB_OFFSET, 0, 0)), s3d.Frame((RIB_OFFSET2, 0, 0))])
s3d.join(base, ribs)