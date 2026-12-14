import sand3d as s3d
import math

BLOCK_WIDTH = 70.0
BLOCK_DEPTH = 30.0
BLOCK_HEIGHT = 10.0
RIB_WIDTH = 20.0
RIB_THICKNESS = 3.0
RIB_HEIGHT = 5.0
POCKET_WIDTH = 12.0
POCKET_HEIGHT = 8.0
POCKET_DEPTH = 6.0
CORNER_FILLET_RADIUS = 2.0
EDGE_CHAMFER = 0.8
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 15.0
COUNTERSINK_DIAMETER = 7.0
COUNTERSINK_ANGLE = 45.0

base = s3d.box("Part", BLOCK_WIDTH, BLOCK_DEPTH, BLOCK_HEIGHT)
s3d.fillet(base, CORNER_FILLET_RADIUS, edges="top")
s3d.chamfer(base, EDGE_CHAMFER, edges="bottom")
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(base, rib)
side_face_height = BLOCK_HEIGHT - CORNER_FILLET_RADIUS - EDGE_CHAMFER
pocket_center_z = EDGE_CHAMFER + side_face_height / 2
pocket_frames = [s3d.Frame((x, 0, pocket_center_z), normal=(1 if x > 0 else -1, 0, 0)) for x in (-BLOCK_WIDTH / 2, BLOCK_WIDTH / 2)]
s3d.pocket(base, s3d.rect(POCKET_WIDTH, POCKET_HEIGHT), depth=POCKET_DEPTH, on=pocket_frames)
countersink_depth = ((COUNTERSINK_DIAMETER - HOLE_DIAMETER) / 2) / math.tan(math.radians(COUNTERSINK_ANGLE) / 2)
s3d.hole(base, HOLE_DIAMETER, on=[s3d.Frame((x, 0, BLOCK_HEIGHT)) for x in (-HOLE_OFFSET, HOLE_OFFSET)], csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))