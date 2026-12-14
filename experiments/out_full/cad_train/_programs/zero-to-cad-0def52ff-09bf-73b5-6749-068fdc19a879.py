import sand3d as s3d
import math

JAW_WIDTH = 80
JAW_HEIGHT = 40
THICKNESS = 10
STEP1_WIDTH = 30
STEP1_DEPTH = 4
STEP2_WIDTH = 20
STEP2_DEPTH = 8
DRAFT_ANGLE = 10
CHAMFER_DIST = 1
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_SPACING = 40
RIB_WIDTH = 6
RIB_HEIGHT = 4
BITE_RADIUS = 12

Y_SHIFT = -(JAW_HEIGHT / 2 + RIB_WIDTH / 2) / 2
jaw = s3d.box("Jaw", JAW_WIDTH, JAW_HEIGHT, THICKNESS)
jaw = s3d.at(jaw, y=Y_SHIFT)
s3d.chamfer(jaw, CHAMFER_DIST)
step1_y = -JAW_HEIGHT / 2 + STEP1_DEPTH / 2 + Y_SHIFT
step1_tool = s3d.extrude("Step 1 cutter", s3d.rect(STEP1_WIDTH, STEP1_DEPTH), STEP1_DEPTH, taper=-DRAFT_ANGLE)
step1_tool = s3d.at(step1_tool, y=step1_y, z=THICKNESS-STEP1_DEPTH)
s3d.cut(jaw, step1_tool)
step2_height = STEP2_DEPTH - STEP1_DEPTH
step2_y = -JAW_HEIGHT / 2 + STEP1_DEPTH + step2_height / 2 + Y_SHIFT
step2_tool = s3d.extrude("Step 2 cutter", s3d.rect(STEP2_WIDTH, step2_height), STEP2_DEPTH, taper=-DRAFT_ANGLE)
step2_tool = s3d.at(step2_tool, y=step2_y, z=THICKNESS-STEP2_DEPTH)
s3d.cut(jaw, step2_tool)
s3d.hole(jaw, MOUNT_HOLE_DIA, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING).move(y=Y_SHIFT))
rib = s3d.box("Back rib", JAW_WIDTH, RIB_WIDTH, RIB_HEIGHT)
rib = s3d.at(rib, y=JAW_HEIGHT/2 + Y_SHIFT, z=0.5)
s3d.join(jaw, rib)