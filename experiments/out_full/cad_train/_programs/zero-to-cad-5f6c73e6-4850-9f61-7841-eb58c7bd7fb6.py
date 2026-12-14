import sand3d as s3d

OUTER_DIAMETER = 70.0
THICKNESS = 8.0
INNER_DIAMETER = 30.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 20.0
CHAMFER = 1.0
RIVET_DIAMETER = 5.0
RIVET_CBORE_DIAMETER = 8.5
RIVET_CBORE_DEPTH = 2.0
RIB_HEIGHT = 2.0
MOUNT_HOLE_DIA = 4.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 8.0

tab_center_x = OUTER_DIAMETER / 2 + TAB_WIDTH / 2
body = s3d.extrude("MainBody", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.chamfer(body, CHAMFER, edges="top")
tab = s3d.at(s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, THICKNESS), x=tab_center_x)
s3d.join(body, tab)
rib = s3d.at(s3d.box("BottomRib", OUTER_DIAMETER * 0.6, THICKNESS / 2, RIB_HEIGHT), z=-RIB_HEIGHT)
s3d.join(body, rib)
s3d.hole(body, INNER_DIAMETER)
s3d.hole(body, MOUNT_HOLE_DIA, on=[(-OUTER_DIAMETER / 2, 0), (OUTER_DIAMETER / 2, 0)])
slot = s3d.at(s3d.box("CableSlot", SLOT_LENGTH, SLOT_WIDTH, THICKNESS + RIB_HEIGHT + CHAMFER), x=tab_center_x, z=-RIB_HEIGHT)
s3d.cut(body, slot)
s3d.hole(body, RIVET_DIAMETER, cbore=(RIVET_CBORE_DIAMETER, RIVET_CBORE_DEPTH), on=(tab_center_x, 0))
s3d.transform(body, x=-TAB_WIDTH / 2, z=RIB_HEIGHT)