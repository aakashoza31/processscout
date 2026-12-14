import sand3d as s3d

PART_HEIGHT = 30.0
OUTER_RADIUS = 45.0
WALL_THICKNESS = 4.0
CHANNEL_DEPTH = 3.0
CHANNEL_FILLET = 1.0
VENT_HOLE_DIAMETER = 10.0

body = s3d.cylinder("Cup", OUTER_RADIUS * 2, PART_HEIGHT)
body = s3d.pocket(body, s3d.circle((OUTER_RADIUS - WALL_THICKNESS) * 2), depth=PART_HEIGHT - WALL_THICKNESS, on=body.face("top"))
body = s3d.hole(body, VENT_HOLE_DIAMETER)
channel = s3d.at(s3d.torus("channel tool", 2 * (OUTER_RADIUS - WALL_THICKNESS / 2), CHANNEL_DEPTH), z=PART_HEIGHT - CHANNEL_DEPTH / 2)
body = s3d.cut(body, channel)
body = s3d.chamfer(body, CHANNEL_FILLET, angle=30)