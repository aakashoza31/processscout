import sand3d as s3d
BASE_WIDTH = 80.0
BASE_HEIGHT = 60.0
THICKNESS = 12.0
POCKET_WIDTH = 30.0
POCKET_HEIGHT = 20.0
RUBBER_THICKNESS = 4.0
EDGE_CHAMFER = 0.5
MOUNT_HOLE_DIAMETER = 6.0
RIB_WIDTH = 5.0
RIB_HEIGHT = 4.0
SLOT_DEPTH = 5.0
SLOT_HEIGHT = 12.0
plate = s3d.at(s3d.box("ShockWallMount", BASE_WIDTH, BASE_HEIGHT, THICKNESS), z=RIB_HEIGHT)
s3d.chamfer(plate, EDGE_CHAMFER, edges="top bottom")
s3d.hole(plate, MOUNT_HOLE_DIAMETER)
pocket = s3d.at(s3d.extrude("pocket_tool", s3d.ellipse(POCKET_WIDTH, POCKET_HEIGHT), RUBBER_THICKNESS + EDGE_CHAMFER), y=-BASE_HEIGHT / 2 + POCKET_HEIGHT / 2, z=THICKNESS + RIB_HEIGHT - RUBBER_THICKNESS)
s3d.cut(plate, pocket)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, BASE_HEIGHT * 0.6, RIB_HEIGHT), on=s3d.grid(4, 1, BASE_WIDTH / 5))
s3d.join(plate, ribs)
slot = s3d.at(s3d.box("slot_tool", BASE_WIDTH + EDGE_CHAMFER * 4, SLOT_DEPTH, SLOT_HEIGHT), z=THICKNESS / 2 + RIB_HEIGHT)
s3d.cut(plate, slot)