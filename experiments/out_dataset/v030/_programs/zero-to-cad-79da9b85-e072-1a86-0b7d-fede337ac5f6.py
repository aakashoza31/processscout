import sand3d as s3d
import math
OUTER_RADIUS = 40.0
THICKNESS = 10.0
TAB_WIDTH = 8.0
TAB_LENGTH = 30.0
FILLET_RADIUS = 2.0
CHAMFER_DEPTH = 1.0
NUM_HOLES = 4
HOLE_START_RADIUS = 8.0
HOLE_SPACING = 5.0

plate = s3d.at(s3d.cylinder("disc", 2 * OUTER_RADIUS, THICKNESS), x=-5)
tab = s3d.at(s3d.box("tab", TAB_LENGTH, TAB_WIDTH, THICKNESS), x=OUTER_RADIUS / 2 + TAB_LENGTH / 2 - 5, z=THICKNESS)
part = s3d.join(plate, tab)
s3d.soften(part, FILLET_RADIUS, angle=89)
s3d.pocket(part, s3d.polygon(12, 2 * HOLE_START_RADIUS * math.sin(math.pi / 12)), depth=2 * THICKNESS, on=part.face("top"))
s3d.pocket(part, s3d.polygon(12, 2 * (HOLE_START_RADIUS + HOLE_SPACING) * math.sin(math.pi / 12)), depth=2 * THICKNESS, on=part.face("top"))
s3d.pocket(part, s3d.polygon(12, 2 * (HOLE_START_RADIUS + 2 * HOLE_SPACING) * math.sin(math.pi / 12)), depth=2 * THICKNESS, on=part.face("top"))
s3d.pocket(part, s3d.polygon(12, 2 * (HOLE_START_RADIUS + 3 * HOLE_SPACING) * math.sin(math.pi / 12)), depth=2 * THICKNESS, on=part.face("top"))
s3d.chamfer(part, CHAMFER_DEPTH, angle=30)