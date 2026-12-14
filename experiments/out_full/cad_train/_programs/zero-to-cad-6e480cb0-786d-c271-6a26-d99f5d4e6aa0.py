import sand3d as s3d
import math

BLOCK_LENGTH = 80.0
BLOCK_WIDTH = 60.0
BLOCK_HEIGHT = 20.0
WALL_THICKNESS = 8.0
FILLET_RADIUS = 3.0
CHAMFER_DISTANCE = 1.5
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0
GROOVE_WIDTH = 15.0
GROOVE_DEPTH = 6.0
BEARING_RADIUS = 15.0
RIB_LENGTH = 20.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 4.0

BEARING_DEPTH = BLOCK_HEIGHT - WALL_THICKNESS
H_TRI = math.sqrt(3) / 2 * HOLE_SPACING

part = s3d.box("Part", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
s3d.fillet(part, FILLET_RADIUS, edges="side")
s3d.chamfer(part, CHAMFER_DISTANCE, edges="bottom")
s3d.pocket(part, s3d.rect(BLOCK_LENGTH + 2 * CHAMFER_DISTANCE, GROOVE_WIDTH), depth=GROOVE_DEPTH, on=part.face("top"))
s3d.pocket(part, s3d.circle(2 * BEARING_RADIUS), depth=BEARING_DEPTH, on=part.face("top"))
s3d.hole(part, HOLE_DIAMETER, on=[(0, 2 * H_TRI / 3), (-HOLE_SPACING / 2, -H_TRI / 3), (HOLE_SPACING / 2, -H_TRI / 3)])
rib = s3d.box("Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT)
ribs = s3d.at(rib, on=[
    s3d.Frame((BLOCK_LENGTH / 2 - RIB_LENGTH / 2, BLOCK_WIDTH / 2 - RIB_WIDTH / 2, BLOCK_HEIGHT)),
    s3d.Frame((BLOCK_LENGTH / 2 - RIB_LENGTH / 2, -BLOCK_WIDTH / 2 + RIB_WIDTH / 2, BLOCK_HEIGHT)),
    s3d.Frame((-BLOCK_LENGTH / 2 + RIB_LENGTH / 2, BLOCK_WIDTH / 2 - RIB_WIDTH / 2, BLOCK_HEIGHT)),
    s3d.Frame((-BLOCK_LENGTH / 2 + RIB_LENGTH / 2, -BLOCK_WIDTH / 2 + RIB_WIDTH / 2, BLOCK_HEIGHT)),
])
s3d.join(part, ribs)
s3d.soften(part, FILLET_RADIUS / 4, angle=30)