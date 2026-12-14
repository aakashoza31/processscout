import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
THICKNESS = 10.0
NOTCH_DEPTH = 5.0
THREAD_DIAMETER = 8.0
THREAD_DEPTH = 6.0
HOLE_DIAMETER = 1.0
HOLE_COUNT = 8
RIB_WIDTH = 5.0
RIB_THICKNESS = 2.0
CHAMFER_SIZE = 0.5
ring = s3d.at(s3d.extrude("Spacer ring", s3d.circle(OUTER_DIAMETER + 2 * NOTCH_DEPTH), THICKNESS), z=0)
s3d.hole(ring, INNER_DIAMETER, depth=THICKNESS)
s3d.hole(ring, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, (INNER_DIAMETER + OUTER_DIAMETER) / 4).move(z=THICKNESS / 2), depth=THICKNESS / 2)
rib_center = INNER_DIAMETER / 2 + RIB_WIDTH / 2
rib_x = s3d.at(s3d.box("Radial rib", RIB_WIDTH, RIB_THICKNESS, THICKNESS), x=rib_center, z=THICKNESS / 2)
rib_y = s3d.at(s3d.box("Radial rib", RIB_WIDTH, RIB_THICKNESS, THICKNESS), x=rib_center, z=THICKNESS / 2, rz=90)
s3d.join(ring, rib_x, rib_y)
s3d.chamfer(ring, CHAMFER_SIZE, edges="top")