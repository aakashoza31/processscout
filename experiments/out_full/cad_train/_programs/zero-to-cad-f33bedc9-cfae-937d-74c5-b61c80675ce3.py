import sand3d as s3d

BLOCK_LENGTH = 70.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 20.0
RIB_LENGTH = 60.0
RIB_WIDTH = 25.0
RIB_HEIGHT = 5.0
HOLE_DIAMETER = 10.0
HOLE_OFFSET_X = 20.0
CHAMFER_DISTANCE = 1.0
FILLET_RADIUS = 0.5
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 4.0
COUNTERBORE_HOLE_DIA = 6.0
POCKET_WIDTH = 30.0
POCKET_DEPTH = 5.0

base = s3d.box("base", BLOCK_LENGTH, BLOCK_WIDTH, BLOCK_HEIGHT)
rib = s3d.at(s3d.box("rib", RIB_LENGTH, RIB_WIDTH, RIB_HEIGHT), z=BLOCK_HEIGHT)
s3d.join(base, rib)
s3d.hole(base, HOLE_DIAMETER, on=( -(BLOCK_LENGTH / 2 - HOLE_OFFSET_X), 0, 0))
# Side-axis frames point the local Z axis toward -Y; holes are centred at the side face.
side_frames = [
s3d.Frame((-BLOCK_LENGTH / 2 + 10, -BLOCK_WIDTH / 2, 0), normal=(0, -1, 0)),
s3d.Frame((BLOCK_LENGTH / 2 - 10, -BLOCK_WIDTH / 2, 0), normal=(0, -1, 0)),
]
s3d.hole(base, COUNTERBORE_HOLE_DIA, on=side_frames)
s3d.hole(base, COUNTERBORE_HOLE_DIA, on=side_frames, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH))
s3d.pocket(base, s3d.rect(POCKET_WIDTH, BLOCK_WIDTH - 20), depth=POCKET_DEPTH, on=base.face("bottom"))
s3d.chamfer(base, CHAMFER_DISTANCE, edges="all", angle=30)
