import sand3d as s3d

LEG_LONG = 80.0
LEG_SHORT = 50.0
THICKNESS = 10.0
THICKNESS_Z = 8.0
FILLET_RADIUS = 5.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 20.0
POCKET_DEPTH_Z = 4.0
EDGE_CLEARANCE = 5.0
HOLE_DIAMETER = 5.0
TAP_DIAMETER = 7.0
TAP_DEPTH = 4.0

bracket = s3d.extrude("LBracket", s3d.poly([
    (0, 0), (0, LEG_SHORT), (THICKNESS, LEG_SHORT),
    (LEG_LONG, LEG_SHORT), (LEG_LONG, THICKNESS), (THICKNESS, THICKNESS),
    s3d.arc(center=(THICKNESS, THICKNESS / 2), r=FILLET_RADIUS, start=90, end=-90),
]), THICKNESS_Z)
s3d.pocket(bracket, s3d.rect(POCKET_WIDTH, POCKET_DEPTH), depth=POCKET_DEPTH_Z,
           on=s3d.Frame((LEG_LONG / 2, LEG_SHORT / 2, THICKNESS_Z)))
face = s3d.Frame((LEG_LONG, LEG_SHORT / 2, THICKNESS_Z / 2), normal=(1, 0, 0), up=(0, 1, 0))
hole_frames = s3d.grid(1, 2, 0, LEG_SHORT - 2 * EDGE_CLEARANCE, on=face)
s3d.hole(bracket, HOLE_DIAMETER, depth=LEG_LONG, on=hole_frames)
s3d.hole(bracket, TAP_DIAMETER, depth=TAP_DEPTH, on=hole_frames)