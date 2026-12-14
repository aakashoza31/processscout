import sand3d as s3d

PLATE_WIDTH = 80.0
PLATE_HEIGHT = 40.0
PLATE_THICKNESS = 8.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 20.0
BOSS_DIAMETER = 20.0
BOSS_HEIGHT = 12.0
HOLE_DIAMETER = 6.0
HOLE_DEPTH = 6.0
CHAMFER_DISTANCE = 2.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
slots = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), PLATE_THICKNESS * 3, both=True)
s3d.cut(plate, s3d.at(slots, y=PLATE_HEIGHT / 2 - PLATE_THICKNESS / 2), s3d.at(s3d.copy(slots), y=-(PLATE_HEIGHT / 2 - PLATE_THICKNESS / 2)))
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=PLATE_THICKNESS + RIB_HEIGHT)
s3d.join(plate, rib, boss)
hole_tool = s3d.at(s3d.cylinder("Hole tool", HOLE_DIAMETER, HOLE_DEPTH), z=PLATE_THICKNESS + RIB_HEIGHT + BOSS_HEIGHT - HOLE_DEPTH)
hole_frames = [s3d.Frame((-BOSS_DIAMETER/2, -BOSS_DIAMETER/2, 0)), s3d.Frame((BOSS_DIAMETER/2, -BOSS_DIAMETER/2, 0)), s3d.Frame((0, BOSS_DIAMETER/2, 0))]
s3d.cut(plate, s3d.at(hole_tool, on=hole_frames))
s3d.chamfer(plate, CHAMFER_DISTANCE, edges="side", angle=30)