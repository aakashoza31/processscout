import sand3d as s3d
OUTER_DIAMETER = 80
WHEEL_THICKNESS = 15
INNER_BORE_DIAMETER = 20
CLEARANCE = 2
TOOTH_HEIGHT = 5
TOOTH_BASE_WIDTH = 5
NUM_TEETH = 30
SLOT_WIDTH = 8
SLOT_LENGTH = 24
NUM_SLOTS = 4
CHAMFER_DISTANCE = 0.2
wheel = s3d.cylinder("Wheel", OUTER_DIAMETER, WHEEL_THICKNESS)
tooth = s3d.at(s3d.box("tooth", TOOTH_BASE_WIDTH, TOOTH_HEIGHT, WHEEL_THICKNESS), x=OUTER_DIAMETER / 2 - TOOTH_HEIGHT / 2, z=0)
teeth = s3d.at(tooth, on=s3d.ring(NUM_TEETH, 0))
s3d.join(wheel, teeth)
s3d.hole(wheel, INNER_BORE_DIAMETER)
slot_center = INNER_BORE_DIAMETER / 2 + CLEARANCE + SLOT_LENGTH / 2
slot = s3d.at(s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, WHEEL_THICKNESS * 2), x=slot_center, z=-WHEEL_THICKNESS / 2)
slots = s3d.at(slot, on=s3d.ring(NUM_SLOTS, 0))
s3d.cut(wheel, slots)
s3d.chamfer(wheel, CHAMFER_DISTANCE, edges="top")