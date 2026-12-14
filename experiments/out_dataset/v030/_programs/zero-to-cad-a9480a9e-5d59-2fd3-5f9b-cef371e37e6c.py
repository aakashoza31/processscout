import sand3d as s3d

BORE_DIAMETER = 75.0
COLLAR_THICKNESS = 12.0
COLLAR_HEIGHT = 12.0
OUTER_CHAMFER = 0.5
SET_SCREW_SLOT_WIDTH = 4.0
SET_SCREW_SLOT_LENGTH = 16.0
HOLE_DIAMETER = 8.0
HOLE_SPACING = 30.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 8.0

outer_radius = BORE_DIAMETER / 2 + COLLAR_THICKNESS
collar = s3d.cylinder("Collar", outer_radius * 2, COLLAR_HEIGHT)
s3d.chamfer(collar, OUTER_CHAMFER, edges="top bottom")
s3d.hole(collar, BORE_DIAMETER)
slot_center_x = outer_radius - SET_SCREW_SLOT_LENGTH / 2
slot = s3d.at(s3d.box("Set screw slot", SET_SCREW_SLOT_WIDTH, COLLAR_HEIGHT, SET_SCREW_SLOT_LENGTH), x=slot_center_x)
s3d.cut(collar, slot)
keyway_center_x = BORE_DIAMETER / 2 + KEYWAY_DEPTH / 2
keyway = s3d.at(s3d.box("Keyway", KEYWAY_WIDTH, KEYWAY_DEPTH, COLLAR_HEIGHT), x=keyway_center_x, rz=45)
s3d.cut(collar, keyway)