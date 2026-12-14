import sand3d as s3d

OUTER_DIAMETER = 80.0
HUB_DIAMETER = 20.0
COVER_THICKNESS = 6.0
HUB_HEIGHT = 8.0
WALL_THICKNESS = 2.0
BOLT_HOLE_DIAMETER = 3.0
BOLT_CIRCLE_DIAMETER = 50.0
NUM_BOLTS = 6
CHAMFER_SIZE = 0.5

cover = s3d.extrude("cover", s3d.circle(OUTER_DIAMETER), COVER_THICKNESS)
hub = s3d.at(s3d.cylinder("hub", HUB_DIAMETER, HUB_HEIGHT), z=COVER_THICKNESS)
s3d.join(cover, hub)
cavity_plate = s3d.at(s3d.cylinder("cavity plate", OUTER_DIAMETER - 2 * WALL_THICKNESS, WALL_THICKNESS), z=WALL_THICKNESS)
cavity_hub = s3d.at(s3d.cylinder("cavity hub", HUB_DIAMETER - 2 * WALL_THICKNESS, HUB_HEIGHT - WALL_THICKNESS), z=COVER_THICKNESS + WALL_THICKNESS)
s3d.join(cavity_plate, cavity_hub)
s3d.cut(cover, cavity_plate)
s3d.hole(cover, BOLT_HOLE_DIAMETER, on=s3d.ring(NUM_BOLTS, BOLT_CIRCLE_DIAMETER / 2))
s3d.chamfer(cover, CHAMFER_SIZE)