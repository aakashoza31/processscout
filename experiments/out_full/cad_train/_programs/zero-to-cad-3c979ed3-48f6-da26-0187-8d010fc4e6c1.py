import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 60.0
RING_WIDTH = 12.0
WALL_THICKNESS = 2.0
GROOVE_DEPTH = 4.0
GROOVE_WIDTH = 3.0
FILLET_RADIUS = 1.5
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 5.0
HOLE_COUNT = 8
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0

body = s3d.cylinder("Ring body", OUTER_DIAMETER, RING_WIDTH)
rib = s3d.at(s3d.cylinder("External radial rib", OUTER_DIAMETER + 2 * RIB_THICKNESS, RIB_HEIGHT), z=(RING_WIDTH - RIB_HEIGHT) / 2)
s3d.join(body, rib)
s3d.pocket(body, s3d.circle(INNER_DIAMETER - 2 * WALL_THICKNESS), depth=RING_WIDTH - WALL_THICKNESS, on=body.face("top"))
groove = s3d.tube("Peripheral groove", OUTER_DIAMETER + 2 * CHAMFER_SIZE * 2, OUTER_DIAMETER - 2 * GROOVE_DEPTH, GROOVE_WIDTH)
s3d.at(groove, z=(RING_WIDTH - GROOVE_WIDTH) / 2)
s3d.cut(body, groove)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, OUTER_DIAMETER / 2 - WALL_THICKNESS / 2).move(z=RING_WIDTH))
s3d.chamfer(body, CHAMFER_SIZE)
