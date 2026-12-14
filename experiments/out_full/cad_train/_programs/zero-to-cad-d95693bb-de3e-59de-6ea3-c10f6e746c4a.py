import sand3d as s3d

BASE_OUTER_RADIUS = 40.0
BASE_HEIGHT = 8.0
PENTAGON_OUTER_RADIUS = 30.0
FRAME_THICKNESS = 3.0
FRAME_HEIGHT = 5.0
SCREW_HOLE_DIA = 4.0
HOLE_COUNT = 8
HOLE_SPACING = 10.0
CHAMFER_DIST = 0.8

base = s3d.cylinder("Base", BASE_OUTER_RADIUS * 2, BASE_HEIGHT)
outer = s3d.extrude("OuterFrame", s3d.polygon(5, PENTAGON_OUTER_RADIUS * 2), FRAME_HEIGHT, on=base.face("top"))
inner = s3d.extrude("InnerFrameCutter", s3d.polygon(5, (PENTAGON_OUTER_RADIUS - FRAME_THICKNESS) * 2), FRAME_HEIGHT, on=base.face("top"))
outer = s3d.cut(outer, inner)
s3d.chamfer(outer, CHAMFER_DIST, edges="side")
s3d.join(base, outer)
s3d.hole(base, SCREW_HOLE_DIA, on=s3d.grid(HOLE_COUNT, 1, HOLE_SPACING))