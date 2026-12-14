import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 8.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 40.0
SLOT_OFFSET = 5.0
FILLET_RADIUS = 3.0
HOLE_DIAMETER = 5.0
HOLE_OFFSET = 10.0
BOSS_RADIUS = 6.0
BOSS_HEIGHT = 4.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0
INNER_FILLET = 3.0
OUTER_CHAMFER = 1.0

plate = s3d.at(s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS), z=RIB_HEIGHT)
boss = s3d.cylinder("Boss", BOSS_RADIUS * 2, BOSS_HEIGHT)
s3d.join(plate, boss)
slot_profile = s3d.poly([(-PLATE_WIDTH / 2 + SLOT_OFFSET, -SLOT_WIDTH / 2), (-PLATE_WIDTH / 2 + SLOT_OFFSET, SLOT_WIDTH / 2), (-PLATE_WIDTH / 2 + SLOT_OFFSET + SLOT_LENGTH, SLOT_WIDTH / 2), (-PLATE_WIDTH / 2 + SLOT_OFFSET + SLOT_LENGTH, -SLOT_WIDTH / 2)])
slot_tool = s3d.extrude("Slot cutter", slot_profile, PLATE_THICKNESS + 2 * RIB_HEIGHT, both=True)
s3d.cut(plate, slot_tool)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, PLATE_WIDTH - 2 * HOLE_OFFSET, PLATE_HEIGHT - 2 * HOLE_OFFSET))
rib_frames = s3d.grid(4, 2, RIB_SPACING, RIB_SPACING).move(x=-RIB_SPACING / 6, y=-RIB_SPACING / 6)
ribs = s3d.at(s3d.box("Rib", RIB_THICKNESS, RIB_HEIGHT, RIB_HEIGHT), on=rib_frames)
s3d.join(plate, ribs)
s3d.chamfer(plate, OUTER_CHAMFER, edges="top")