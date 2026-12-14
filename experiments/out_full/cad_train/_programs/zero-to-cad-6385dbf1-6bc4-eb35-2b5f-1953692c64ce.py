import sand3d as s3d
OUTER_DIAMETER = 80.0
INNER_BORE_DIAMETER = 20.0
PULLEY_WIDTH = 20.0
RIM_FILLET_RADIUS = 4.0
GROOVE_COUNT = 6
GROOVE_WIDTH = 4.0
GROOVE_DEPTH = 5.0
RIB_COUNT = 4
RIB_HEIGHT = 6.0
RIB_THICKNESS = 3.0
KEY_SLOT_WIDTH = 6.0
KEY_SLOT_LENGTH = 30.0
KEY_SLOT_DEPTH = 4.0
base = s3d.cylinder("Pulley", OUTER_DIAMETER, PULLEY_WIDTH)
s3d.hole(base, INNER_BORE_DIAMETER)
s3d.chamfer(base, RIM_FILLET_RADIUS, angle=30)
slot = s3d.at(s3d.box("KeySlot", KEY_SLOT_WIDTH, KEY_SLOT_LENGTH, KEY_SLOT_DEPTH * 2), z=PULLEY_WIDTH / 2 - KEY_SLOT_DEPTH)
s3d.cut(base, slot)
rib_center_radius = INNER_BORE_DIAMETER / 2 + (OUTER_DIAMETER / 2 - INNER_BORE_DIAMETER / 2) / 2
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, PULLEY_WIDTH * 2), on=s3d.ring(RIB_COUNT, rib_center_radius), z=-PULLEY_WIDTH / 2)
s3d.join(base, ribs)
groove_center_radius = OUTER_DIAMETER / 2 - GROOVE_DEPTH / 2
grooves = s3d.at(s3d.box("GrooveCutter", GROOVE_DEPTH, GROOVE_WIDTH, PULLEY_WIDTH * 2), on=s3d.ring(GROOVE_COUNT, groove_center_radius), z=-PULLEY_WIDTH / 2)
s3d.cut(base, grooves)