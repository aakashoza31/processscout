import sand3d as s3d

BASE_DIAMETER = 60.0
BASE_HEIGHT = 30.0
WALL_THICKNESS = 2.0
POCKET_RADIUS = 15.0
POCKET_DEPTH = 10.0
CHAMFER_SIZE = 1.0
SLOT_WIDTH = 5.0

body = s3d.cylinder("Part", BASE_DIAMETER, BASE_HEIGHT)
cavity = s3d.at(s3d.cylinder("Interior cavity", BASE_DIAMETER - WALL_THICKNESS * 2, BASE_HEIGHT - WALL_THICKNESS * 2), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.hole(body, POCKET_RADIUS * 2, depth=WALL_THICKNESS, on=body.face("top"))
slot = s3d.at(s3d.box("Side slot", WALL_THICKNESS * 2, BASE_DIAMETER, SLOT_WIDTH), x=BASE_DIAMETER / 2 - WALL_THICKNESS / 2, z=BASE_HEIGHT / 2 - SLOT_WIDTH / 2)
other_slot = s3d.transform(s3d.copy(slot), mirror="x")
s3d.cut(body, slot, other_slot)
s3d.chamfer(body, CHAMFER_SIZE, edges="top", angle=30)