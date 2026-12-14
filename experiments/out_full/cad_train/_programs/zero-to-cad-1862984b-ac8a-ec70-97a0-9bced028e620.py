import sand3d as s3d
import math

LINEAR_WIDTH = 60.0
DEPTH = 12.0
HEIGHT = 15.0
ARC_OUTER_DIAMETER = 100.0
TAB_THICKNESS = 6.0
TAB_LENGTH = 20.0
TAB_HEIGHT = 10.0
CHAMFER_DIST = 1.0
POCKET_DIAMETER = 6.0
POCKET_OFFSET = 5.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 15.0
HOLE_ROWS = 2
HOLE_COLS = 2

ARC_CENTER_DIAMETER = ARC_OUTER_DIAMETER - DEPTH
ARC_CENTER_RADIUS = ARC_CENTER_DIAMETER / 2
ARC_CENTER_Y = -math.sqrt(ARC_CENTER_RADIUS**2 - (LINEAR_WIDTH / 2)**2)
INNER_RADIUS = ARC_CENTER_RADIUS - DEPTH / 2
OUTER_RADIUS = ARC_CENTER_RADIUS + DEPTH / 2
LEFT_ANGLE = math.degrees(math.atan2(-ARC_CENTER_Y, -LINEAR_WIDTH / 2))
RIGHT_ANGLE = math.degrees(math.atan2(-ARC_CENTER_Y, LINEAR_WIDTH / 2))
X_CENTRE = 22.045
Y_CENTRE = 6.712

band = s3d.extrude("curved band", s3d.poly([
    s3d.arc(center=(LINEAR_WIDTH / 2 - X_CENTRE, ARC_CENTER_Y - Y_CENTRE), r=INNER_RADIUS, start=LEFT_ANGLE, end=RIGHT_ANGLE),
    s3d.arc(center=(LINEAR_WIDTH / 2 - X_CENTRE, ARC_CENTER_Y - Y_CENTRE), r=OUTER_RADIUS, start=RIGHT_ANGLE, end=LEFT_ANGLE),
]), HEIGHT)
tab = s3d.extrude("tab", s3d.rect(TAB_LENGTH, TAB_THICKNESS, chamfer=CHAMFER_DIST), TAB_HEIGHT)
tab = s3d.at(tab, x=-TAB_LENGTH / 2 - X_CENTRE, y=-Y_CENTRE, z=(HEIGHT - TAB_HEIGHT) / 2)
band = s3d.join(band, tab)
s3d.hole(band, POCKET_DIAMETER, on=s3d.Frame((-X_CENTRE, POCKET_OFFSET - Y_CENTRE, HEIGHT / 2), normal=(0, 1, 0)), depth=DEPTH * 2)
array_center_x = LINEAR_WIDTH / 2 - X_CENTRE
array_center_y = ARC_CENTER_Y + OUTER_RADIUS - Y_CENTRE
hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(x=array_center_x, y=array_center_y)
s3d.hole(band, HOLE_DIAMETER, on=hole_frames)
s3d.hole(band, HOLE_DIAMETER * 1.5, depth=HOLE_DIAMETER * 0.8, on=hole_frames.move(z=HEIGHT - HOLE_DIAMETER * 0.4))