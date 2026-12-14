import sand3d as s3d

PLATE_LENGTH = 100
PLATE_WIDTH = 80
PLATE_THICKNESS = 6
BOSS_DIAMETER = 30
BOSS_HEIGHT = 12
THREAD_DIAMETER = 8
THREAD_DEPTH = 10
SLOT_WIDTH = 6
SLOT_LENGTH = 30
SLOT_MARGIN = 10
CHAMFER_DISTANCE = 1

slot_offset = PLATE_LENGTH / 2 - SLOT_LENGTH / 2 - SLOT_MARGIN
plate = s3d.extrude("Result", s3d.rect(PLATE_LENGTH, PLATE_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=0)
s3d.join(plate, boss)
s3d.hole(plate, THREAD_DIAMETER, depth=THREAD_DEPTH)
slots = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, chamfer=CHAMFER_DISTANCE), PLATE_THICKNESS + BOSS_HEIGHT)
frames = [s3d.Frame((slot_offset, slot_offset, 0)).turn(rz=45), s3d.Frame((-slot_offset, slot_offset, 0)).turn(rz=45), s3d.Frame((slot_offset, -slot_offset, 0)).turn(rz=45), s3d.Frame((-slot_offset, -slot_offset, 0)).turn(rz=45)]
s3d.cut(plate, s3d.at(slots, on=frames))