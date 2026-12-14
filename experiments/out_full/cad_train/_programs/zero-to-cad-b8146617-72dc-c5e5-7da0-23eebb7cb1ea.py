import sand3d as s3d

OVERALL_WIDTH = 70
OVERALL_HEIGHT = 30
BASE_THICKNESS = 10
WALL_THICKNESS = 0.5
SLOT_WIDTH = 12
SLOT_HEIGHT = OVERALL_HEIGHT * 0.8
RELIEF_WIDTH = 20
RELIEF_HEIGHT = 8
RELIEF_DEPTH = 1.5
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 1.5

base = s3d.extrude("Knob", s3d.rect(OVERALL_WIDTH, OVERALL_HEIGHT), BASE_THICKNESS)
s3d.fillet(base, FILLET_RADIUS, edges="side")
s3d.chamfer(base, CHAMFER_SIZE, edges="bottom")
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_HEIGHT), BASE_THICKNESS * 2)
s3d.cut(base, slot)
relief = s3d.extrude("Relief", s3d.rect(RELIEF_WIDTH, RELIEF_HEIGHT), RELIEF_DEPTH)
s3d.at(relief, z=BASE_THICKNESS)
s3d.join(base, relief)