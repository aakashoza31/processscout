import sand3d as s3d
import math

BLOCK_LENGTH = 60.0
BLOCK_WIDTH = 40.0
BLOCK_HEIGHT = 20.0
FLANGE_LENGTH = 80.0
FLANGE_WIDTH = 20.0
FLANGE_THICKNESS = 8.0
BORE_DIAMETER = 15.0
CHAMFER_DIST = 2.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING = 25.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 12.0
RIB_SPACING = 30.0

part = s3d.box("block", BLOCK_WIDTH, BLOCK_LENGTH, BLOCK_HEIGHT)
flange = s3d.at(s3d.box("flange", FLANGE_WIDTH, FLANGE_LENGTH, FLANGE_THICKNESS), z=BLOCK_HEIGHT)
part = s3d.join(part, flange)
s3d.chamfer(part, CHAMFER_DIST, angle=45)
s3d.hole(part, BORE_DIAMETER)
side_frames = s3d.grid(1, 2, 0, MOUNT_HOLE_SPACING).move(z=BLOCK_HEIGHT / 2).turn(ry=90)
side_tools = s3d.at(s3d.cylinder("mount hole tool", MOUNT_HOLE_DIA, BLOCK_WIDTH + 2 * CHAMFER_DIST), on=side_frames)
s3d.cut(part, side_tools)
for x, y in [(-RIB_SPACING / 2, -BLOCK_LENGTH / 2 + RIB_THICKNESS / 2), (RIB_SPACING / 2, BLOCK_LENGTH / 2 - RIB_THICKNESS / 2)]:
    pocket = s3d.at(s3d.box("rib recess tool", RIB_THICKNESS, RIB_THICKNESS, RIB_HEIGHT), x=x, y=y, z=BLOCK_HEIGHT / 2 - RIB_HEIGHT / 2)
    s3d.cut(part, pocket)