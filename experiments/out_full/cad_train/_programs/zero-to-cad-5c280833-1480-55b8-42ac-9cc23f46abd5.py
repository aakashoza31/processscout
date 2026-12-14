import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 60.0
PLATE_THICKNESS = 5.0
CORNER_FILLET_RADIUS = 4.0
EDGE_CHAMFER = 0.5
HOLE_RADIUS = 3.0
HOLE_PITCH_X = 15.0
HOLE_PITCH_Y = 20.0
HOLES_X = 4
HOLES_Y = 3
SLOT_PROFILE_WIDTH = 6.0
SLOT_PROFILE_HEIGHT = 3.0
SLOT_LENGTH = 30.0

plate = s3d.extrude("BasePlate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, r=CORNER_FILLET_RADIUS), PLATE_THICKNESS - EDGE_CHAMFER)
top = s3d.extrude("TopBevel", s3d.rect(PLATE_WIDTH - 2 * EDGE_CHAMFER, PLATE_DEPTH - 2 * EDGE_CHAMFER, r=CORNER_FILLET_RADIUS - EDGE_CHAMFER), EDGE_CHAMFER, on=plate.face("top"))
s3d.join(plate, top)
s3d.pocket(plate, s3d.rect(PLATE_WIDTH * 0.4, PLATE_THICKNESS * 1.2), depth=PLATE_THICKNESS * 0.6, on=plate.face("bottom"))
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(HOLES_X, HOLES_Y, HOLE_PITCH_X, HOLE_PITCH_Y))
slot_tool = s3d.box("SideSlot", SLOT_PROFILE_HEIGHT * 2, SLOT_LENGTH, SLOT_PROFILE_HEIGHT)
slot_tool = s3d.at(slot_tool, x=PLATE_WIDTH / 2, y=SLOT_LENGTH / 2, z=PLATE_THICKNESS / 2)
s3d.cut(plate, slot_tool)