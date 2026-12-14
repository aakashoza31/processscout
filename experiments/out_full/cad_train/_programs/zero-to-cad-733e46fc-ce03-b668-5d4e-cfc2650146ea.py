import sand3d as s3d

OUTER_DIAMETER = 80.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
PROTRUSION_DIAMETER = 30.0
PROTRUSION_HEIGHT = 10.0
FILLET_RADIUS = 4.0
GROOVE_DIAMETER = 40.0
GROOVE_DEPTH = 3.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET_RADIUS = 35.0
MOUNT_HOLE_COUNT = 6

body = s3d.cylinder("cap", OUTER_DIAMETER, CAP_HEIGHT)
s3d.fillet(body, FILLET_RADIUS, edges="top bottom")
cavity = s3d.cylinder("interior cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT - 2 * WALL_THICKNESS)
s3d.fillet(cavity, FILLET_RADIUS, edges="top bottom")
s3d.cut(body, s3d.at(cavity, z=WALL_THICKNESS))
s3d.pocket(body, s3d.circle(GROOVE_DIAMETER), GROOVE_DEPTH, on=body.face("top"))
boss = s3d.at(s3d.cylinder("central protrusion", PROTRUSION_DIAMETER, PROTRUSION_HEIGHT), z=CAP_HEIGHT)
s3d.join(body, boss)
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=CAP_HEIGHT + 2 * WALL_THICKNESS, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_OFFSET_RADIUS))