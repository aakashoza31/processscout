import sand3d as s3d

LENGTH = 80.0
OUTER_WIDTH = 20.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 2.0
CHAMFER_SIZE = 0.8
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 5.0
INNER_WIDTH = OUTER_WIDTH - 2 * WALL_THICKNESS
RIB_WIDTH = INNER_WIDTH - 2 * WALL_THICKNESS
RIB_LENGTH = LENGTH - 2 * WALL_THICKNESS

outer = s3d.box("tube", OUTER_WIDTH, OUTER_WIDTH, LENGTH)
opening = s3d.box("opening", INNER_WIDTH, INNER_WIDTH, LENGTH)
tube = s3d.cut(outer, opening)
rib_center = OUTER_WIDTH / 2 + RIB_LENGTH / 2
rib = s3d.box("radial rib", RIB_LENGTH, RIB_WIDTH, RIB_THICKNESS)
ribs = s3d.at(rib, on=s3d.ring(4, rib_center), z=LENGTH / 2 - RIB_THICKNESS / 2)
s3d.join(tube, ribs)
s3d.chamfer(tube, CHAMFER_SIZE, angle=30)