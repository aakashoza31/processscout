import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
THICKNESS = 12.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 6.0
RIB_THICKNESS = 2.0
TOOTH_WIDTH = 3.0
TOOTH_DEPTH = 4.0
TOOTH_COUNT = 22
RELIEF_DIAMETER = 5.0
CHAMFER_DIST = 0.5

gear = s3d.tube("gear", OUTER_RADIUS * 2, INNER_RADIUS * 2, THICKNESS)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICKNESS), z=THICKNESS)
ribs = s3d.at(ribs, on=s3d.ring(8, OUTER_RADIUS - RIB_THICKNESS / 2))
s3d.join(gear, ribs)
s3d.chamfer(gear, CHAMFER_DIST, edges="all", angle=30)

cutters = s3d.at(s3d.box("tooth cutter", TOOTH_DEPTH, TOOTH_WIDTH, TOOTH_WIDTH), z=-TOOTH_WIDTH / 2, on=s3d.ring(TOOTH_COUNT, INNER_RADIUS - TOOTH_DEPTH / 2))
s3d.cut(gear, cutters)
