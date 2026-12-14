import sand3d as s3d

BORE_DIAMETER = 69.0
OUTER_DIAMETER = 100.0
COLLAR_WIDTH = 30.0
KEYWAY_WIDTH = 8.0
KEYWAY_DEPTH = 6.0
HOLE_DIAMETER = 7.0
CBORE_DIAMETER = 12.0
CBORE_DEPTH = 4.0
HOLE_OFFSET_RADIAL = OUTER_DIAMETER / 2 - 15.0
CHAMFER_DISTANCE = 0.5
VENT_SLOT_WIDTH = 4.0
VENT_SLOT_LENGTH = 20.0
VENT_SPACING = 12.0
TAB_WIDTH = 6.0
TAB_HEIGHT = 10.0
TAB_THICKNESS = 5.0

def make_tab(x, y, angle):
    tab = s3d.box("Tab", TAB_WIDTH, TAB_HEIGHT, TAB_THICKNESS)
    return s3d.at(tab, x=x, y=y, z=COLLAR_WIDTH / 2 + TAB_THICKNESS / 2, rz=angle)

collar = s3d.cylinder("Collar", OUTER_DIAMETER, COLLAR_WIDTH)
s3d.hole(collar, BORE_DIAMETER)
keyway = s3d.at(s3d.box("Keyway", KEYWAY_WIDTH, COLLAR_WIDTH, KEYWAY_DEPTH), x=BORE_DIAMETER / 2 - KEYWAY_WIDTH / 2, z=COLLAR_WIDTH / 2)
s3d.cut(collar, keyway)
s3d.hole(collar, HOLE_DIAMETER, on=[(HOLE_OFFSET_RADIAL, 0), (-HOLE_OFFSET_RADIAL, 0)], cbore=(CBORE_DIAMETER, CBORE_DEPTH))
tabs = [make_tab(OUTER_DIAMETER / 2, 0, 0), make_tab(0, OUTER_DIAMETER / 2, 90), make_tab(-OUTER_DIAMETER / 2, 0, 180), make_tab(0, -OUTER_DIAMETER / 2, 270)]
s3d.join(collar, tabs)
s3d.chamfer(collar, CHAMFER_DISTANCE, edges="top bottom")