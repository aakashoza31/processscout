import sand3d as s3d

WIDTH = 60.0
DEPTH = 40.0
PLATE_THICKNESS = 5.0
GAP = 15.0
WEB_THICKNESS = 5.0
SLOT_WIDTH = 12.0
SLOT_HEIGHT = 30.0
FILLET_RADIUS = 3.0
CHAMFER = 1.0
HOLE_DIA = 4.0
HOLE_SPACING = 20.0
HOLE_EDGE_MARGIN = 5.0

bottom = s3d.box("Z spacer", WIDTH, DEPTH, PLATE_THICKNESS)
top = s3d.at(s3d.box("top plate", WIDTH, DEPTH, PLATE_THICKNESS), z=PLATE_THICKNESS + GAP)
web = s3d.at(s3d.box("rear web", WIDTH, WEB_THICKNESS, GAP), y=DEPTH / 2 - WEB_THICKNESS / 2, z=PLATE_THICKNESS)
part = s3d.join(bottom, top, web)
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, DEPTH + PLATE_THICKNESS + GAP, SLOT_HEIGHT), z=PLATE_THICKNESS + GAP / 2 - SLOT_HEIGHT / 2)
s3d.cut(part, slot)
s3d.hole(part, HOLE_DIA, on=s3d.grid(3, 1, HOLE_SPACING).move(x=-WIDTH / 2 + HOLE_EDGE_MARGIN))
s3d.fillet(part, FILLET_RADIUS, edges="side")
s3d.chamfer(part, CHAMFER, angle=30)