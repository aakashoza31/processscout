import sand3d as s3d

OUTER_RADIUS = 40
WALL_THICKNESS = 5
RING_WIDTH = 10
RIB_HEIGHT = 4
RIB_WIDTH = 6
HOLE_DIAMETER = 4
HOLE_COUNT = 6
FILLET_RADIUS = 0.8
CHAMFER_DISTANCE = 0.5

body = s3d.extrude("Ring", s3d.circle(OUTER_RADIUS * 2), RING_WIDTH)
s3d.pocket(body, s3d.circle((OUTER_RADIUS - WALL_THICKNESS) * 2), depth=RING_WIDTH - WALL_THICKNESS, on=body.face("top"))
rib = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), RING_WIDTH), x=OUTER_RADIUS - WALL_THICKNESS + RIB_WIDTH / 2 - 0.25, y=RIB_HEIGHT / 2 - 0.25)
s3d.join(body, rib)
s3d.hole(body, HOLE_DIAMETER, on=s3d.ring(HOLE_COUNT, OUTER_RADIUS - WALL_THICKNESS / 2).move(x=-0.25, y=-0.25))
s3d.fillet(body, FILLET_RADIUS, edges="top")