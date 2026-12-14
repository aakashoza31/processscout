import sand3d as s3d

PLATE_LENGTH = 80.0
PLATE_WIDTH = 30.0
PLATE_THICKNESS = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 2.0
RIB_LENGTH = PLATE_LENGTH - 10.0
HOLE_DIAMETER = 10.0
HOLE_OFFSET_X = 20.0
SLOT_LENGTH = 15.0
SLOT_WIDTH = 4.0
SLOT_OFFSET = 10.0
CHAMFER_DISTANCE = 2.0
REINFORCE_RIB_WIDTH = 4.0
REINFORCE_RIB_HEIGHT = 1.5
REINFORCE_RIB_LENGTH = PLATE_LENGTH - 20.0

plate = s3d.extrude("Base", s3d.rect(PLATE_LENGTH, PLATE_WIDTH), PLATE_THICKNESS)
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="top")
top_rib = s3d.at(s3d.box("Top_Rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=PLATE_THICKNESS)
s3d.join(plate, top_rib)
s3d.hole(plate, HOLE_DIAMETER, on=(HOLE_OFFSET_X, 0))
slot = s3d.box("Side_Slot", SLOT_LENGTH, PLATE_THICKNESS, SLOT_WIDTH)
slot_a = s3d.at(s3d.copy(slot), x=SLOT_OFFSET, y=PLATE_WIDTH / 2 - PLATE_THICKNESS / 2, z=(PLATE_THICKNESS - SLOT_WIDTH) / 2)
slot_b = s3d.at(slot, x=-SLOT_OFFSET, y=-(PLATE_WIDTH / 2 - PLATE_THICKNESS / 2), z=(PLATE_THICKNESS - SLOT_WIDTH) / 2)
s3d.cut(plate, slot_a, slot_b)
reinforce_y = PLATE_WIDTH / 2 - REINFORCE_RIB_WIDTH / 2 - 2.0
bottom_rib = s3d.box("Bottom_Rib", REINFORCE_RIB_LENGTH, REINFORCE_RIB_WIDTH, REINFORCE_RIB_HEIGHT)
ribs = s3d.at(bottom_rib, y=reinforce_y, z=-REINFORCE_RIB_HEIGHT)
other_rib = s3d.at(s3d.copy(bottom_rib), y=-reinforce_y, z=-REINFORCE_RIB_HEIGHT)
s3d.join(plate, ribs, other_rib)