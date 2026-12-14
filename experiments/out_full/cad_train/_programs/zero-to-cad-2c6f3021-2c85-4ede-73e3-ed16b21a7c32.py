import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_DEPTH = 30.0
PLATE_THICKNESS = 8.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 6.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_OFFSET = 25.0
MOUNTING_HOLE_DIAMETER = 4.0
MOUNTING_CBORE_DIAMETER = 7.0
MOUNTING_CBORE_DEPTH = 3.0
MOUNTING_HOLE_OFFSET = 10.0
CHAMFER_DISTANCE = 1.0
FILLET_RADIUS = 2.0

base = s3d.extrude("base_plate", s3d.rect(PLATE_WIDTH, PLATE_DEPTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
slot_tool = s3d.extrude("slot_tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), 2 * PLATE_THICKNESS, both=True)
slot_tools = s3d.at(slot_tool, on=s3d.grid(2, 1, 2 * SLOT_OFFSET), z=PLATE_THICKNESS / 2)
s3d.cut(base, slot_tools)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS)
s3d.fillet(boss, FILLET_RADIUS, edges="top")
s3d.join(base, boss)
hole_frames = [s3d.Frame((-MOUNTING_HOLE_OFFSET, PLATE_DEPTH / 2, PLATE_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((MOUNTING_HOLE_OFFSET, PLATE_DEPTH / 2, PLATE_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1))]
s3d.hole(base, MOUNTING_HOLE_DIAMETER, on=hole_frames, depth=PLATE_DEPTH)
s3d.hole(base, MOUNTING_HOLE_DIAMETER, on=hole_frames, depth=PLATE_DEPTH, cbore=(MOUNTING_CBORE_DIAMETER, MOUNTING_CBORE_DEPTH))