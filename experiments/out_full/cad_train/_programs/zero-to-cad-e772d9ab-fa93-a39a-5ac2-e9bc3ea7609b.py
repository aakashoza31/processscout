import sand3d as s3d

ARM_HALF = 30.0
ARM_WIDTH = 12.0
THICKNESS = 8.0
CENTRAL_HOLE_DIA = 6.0
END_HOLE_DIA = 4.0
SLOT_WIDTH = 3.0
SLOT_LENGTH = 20.0
SLOT_DEPTH = THICKNESS / 2
CHAMFER_DIST = 0.5
BOSS_DIA = 5.0
BOSS_HEIGHT = THICKNESS / 2
BOSS_OFFSET = CENTRAL_HOLE_DIA / 2 + BOSS_DIA / 2 + 0.5

outline = [
    (ARM_HALF, ARM_WIDTH / 2),
    (ARM_WIDTH / 2, ARM_WIDTH / 2),
    (ARM_WIDTH / 2, ARM_HALF),
    (-ARM_WIDTH / 2, ARM_HALF),
    (-ARM_WIDTH / 2, ARM_WIDTH / 2),
    (-ARM_HALF, ARM_WIDTH / 2),
    (-ARM_HALF, -ARM_WIDTH / 2),
    (-ARM_WIDTH / 2, -ARM_WIDTH / 2),
    (-ARM_WIDTH / 2, -ARM_HALF),
    (ARM_WIDTH / 2, -ARM_HALF),
    (ARM_WIDTH / 2, -ARM_WIDTH / 2),
    (ARM_HALF, -ARM_WIDTH / 2),
]
plate = s3d.extrude("cross arm", s3d.poly(outline, chamfer=CHAMFER_DIST), THICKNESS)
s3d.hole(plate, CENTRAL_HOLE_DIA)
s3d.hole(plate, END_HOLE_DIA, on=s3d.ring(4, ARM_HALF, start=0, angle=360).turn(rz=90))
slots = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_LENGTH, SLOT_DEPTH + THICKNESS), on=s3d.ring(4, ARM_HALF / 2, start=0, angle=360).turn(rz=90), z=THICKNESS - SLOT_DEPTH)
s3d.cut(plate, slots)
bosses = s3d.at(s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT), on=s3d.ring(4, BOSS_OFFSET, start=0, angle=360).turn(rz=90), z=THICKNESS - BOSS_HEIGHT)
s3d.join(plate, bosses)