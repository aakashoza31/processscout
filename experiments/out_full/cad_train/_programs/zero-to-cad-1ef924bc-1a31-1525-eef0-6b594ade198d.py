import sand3d as s3d

FRAME_WIDTH = 80.0
FRAME_HEIGHT = 60.0
FRAME_DEPTH = 12.0
FRAME_THICKNESS = 6.0
GUSSET_HEIGHT = 30.0
GUSSET_BASE = 40.0
GUSSET_THICKNESS = 6.0
DOWEL_DIAMETER = 8.0
DOWEL_DEPTH = 8.0
CHAMFER_SIZE = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_OFFSET = 8.0

frame = s3d.box("Frame", FRAME_WIDTH, FRAME_HEIGHT, FRAME_DEPTH)
s3d.pocket(frame, s3d.rect(FRAME_WIDTH - 2 * FRAME_THICKNESS, FRAME_HEIGHT - 2 * FRAME_THICKNESS), FRAME_DEPTH - FRAME_THICKNESS, on=frame.face("top"))
gusset_profile = s3d.poly([(0, 0), (0, GUSSET_BASE), (-GUSSET_HEIGHT, 0)])
gusset = s3d.extrude("Gusset", gusset_profile, GUSSET_THICKNESS)
gusset = s3d.at(gusset, x=FRAME_WIDTH / 2 - 0.01, y=0, z=0, ry=90)
s3d.join(frame, gusset)
s3d.hole(frame, DOWEL_DIAMETER, depth=DOWEL_DEPTH, on=s3d.Frame((FRAME_WIDTH / 2 + GUSSET_THICKNESS, GUSSET_BASE / 3, GUSSET_HEIGHT / 2), normal=(1, 0, 0)))
s3d.hole(frame, MOUNT_HOLE_DIAMETER, depth=FRAME_WIDTH + GUSSET_THICKNESS + FRAME_DEPTH + GUSSET_HEIGHT, on=[s3d.Frame((0, FRAME_HEIGHT / 2 - MOUNT_HOLE_OFFSET, FRAME_DEPTH / 2), normal=(1, 0, 0)), s3d.Frame((0, -FRAME_HEIGHT / 2 + MOUNT_HOLE_OFFSET, FRAME_DEPTH / 2), normal=(1, 0, 0))])
s3d.chamfer(frame, CHAMFER_SIZE, edges="top")
s3d.transform(frame, x=-3, y=-5, z=0)