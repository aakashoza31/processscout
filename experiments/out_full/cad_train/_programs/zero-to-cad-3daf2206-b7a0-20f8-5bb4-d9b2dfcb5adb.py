import sand3d as s3d
import math

OUTER_DIAMETER = 80.0
THICKNESS = 8.0
GROOVE_RADIUS = 35.0
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 2.0
CENTRAL_HOLE_DIAMETER = 15.0
CENTRAL_HOLE_DEPTH = 6.0
INNER_FILLET_RADIUS = 1.0
CHAMFER_DISTANCE = 0.5
TAB_WIDTH = 6.0
TAB_HEIGHT = 4.0
TAB_THICKNESS = 2.0
TAB_OFFSET_ANGLE = 30.0

disc = s3d.cylinder("Disc", OUTER_DIAMETER, THICKNESS)
# The groove is an annular cutter, placed down from the top face.
groove_outer = s3d.cylinder("Groove outer", 2 * (GROOVE_RADIUS + GROOVE_WIDTH / 2), GROOVE_DEPTH)
groove_inner = s3d.cylinder("Groove core", 2 * (GROOVE_RADIUS - GROOVE_WIDTH / 2), GROOVE_DEPTH)
groove = s3d.cut(groove_outer, groove_inner)
groove = s3d.at(groove, z=THICKNESS - GROOVE_DEPTH)
disc = s3d.cut(disc, groove)
s3d.hole(disc, CENTRAL_HOLE_DIAMETER, depth=CENTRAL_HOLE_DEPTH)
tab_x = (OUTER_DIAMETER / 2 - TAB_THICKNESS / 2) * math.cos(math.radians(TAB_OFFSET_ANGLE))
tab_y = (OUTER_DIAMETER / 2 - TAB_THICKNESS / 2) * math.sin(math.radians(TAB_OFFSET_ANGLE))
tab = s3d.box("Lid fixer tab", TAB_WIDTH, TAB_THICKNESS, TAB_HEIGHT)
tab = s3d.at(tab, x=tab_x, y=tab_y, z=THICKNESS - TAB_HEIGHT)
disc = s3d.join(disc, tab)
s3d.chamfer(disc, CHAMFER_DISTANCE, angle=20)