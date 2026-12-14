import sand3d as s3d

OUTER_RADIUS = 45.0
INNER_REFERENCE_RADIUS = 37.5
HUB_RADIUS = 14.0
HUB_HOLE_RADIUS = 4.25
BOLT_CIRCLE_RADIUS = 26.0
BOLT_HOLE_RADIUS = 11.5
PLATE_THICKNESS = 5.0
HUB_HEIGHT = 7.0
BASE_Z = 25.0
OUTER_EDGE_FILLET = 1.5
SEGMENTS = 192

plate = s3d.extrude("plate", s3d.circle(OUTER_RADIUS * 2), PLATE_THICKNESS)
hub = s3d.cylinder("hub", HUB_RADIUS * 2, HUB_HEIGHT)
s3d.join(plate, hub)
s3d.hole(plate, BOLT_HOLE_RADIUS * 2, on=s3d.ring(4, BOLT_CIRCLE_RADIUS), depth=PLATE_THICKNESS)
s3d.hole(plate, HUB_HOLE_RADIUS * 2, depth=HUB_HEIGHT)
s3d.fillet(plate, OUTER_EDGE_FILLET, edges=["plate.top", "plate.bottom"])
