import sand3d as s3d

OUTER_DIA = 60
LENGTH = 30
WALL_THICKNESS = 3
FILLET_RADIUS = 2
CHAMFER_DIST = 1
KEY_SLOT_WIDTH = 8
KEY_SLOT_HEIGHT = 12
KEY_SLOT_DEPTH = 2
MOUNT_HOLE_DIA = 4
MOUNT_HOLE_SPACING = 40

body = s3d.cylinder("ClosedShell", OUTER_DIA, LENGTH)
s3d.fillet(body, WALL_THICKNESS, edges="top bottom")
cavity = s3d.at(s3d.cylinder("InteriorCavity", OUTER_DIA - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, FILLET_RADIUS * 2, depth=2 * WALL_THICKNESS, on=body.face("top"))
s3d.chamfer(body, CHAMFER_DIST, edges="top", angle=45)
s3d.pocket(body, s3d.rect(KEY_SLOT_WIDTH, KEY_SLOT_HEIGHT), depth=KEY_SLOT_DEPTH + WALL_THICKNESS, on=body.face("top"))
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))