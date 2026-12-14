import sand3d as s3d

CLIP_WIDTH = 60.0
CLIP_DEPTH = 15.0
CLIP_THICKNESS = 4.0
TAB_WIDTH = 12.0
TAB_HEIGHT = 5.0
ARM_WIDTH = 5.0
ARM_LENGTH = 20.0
ARM_THICKNESS = 2.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 20.0
FILLET_RADIUS = 1.5
CHAMFER_DISTANCE = 0.5

clip = s3d.extrude("clip", s3d.poly([
    (-CLIP_WIDTH / 2, -CLIP_DEPTH / 2 - 1),
    (CLIP_WIDTH / 2, -CLIP_DEPTH / 2 - 1),
    (CLIP_WIDTH / 2, CLIP_DEPTH / 2 - TAB_HEIGHT - 1),
    (TAB_WIDTH / 2, CLIP_DEPTH / 2 - TAB_HEIGHT - 1),
    (TAB_WIDTH / 2, CLIP_DEPTH / 2 - 1),
    (-TAB_WIDTH / 2, CLIP_DEPTH / 2 - 1),
    (-TAB_WIDTH / 2, CLIP_DEPTH / 2 - TAB_HEIGHT - 1),
    (-CLIP_WIDTH / 2, CLIP_DEPTH / 2 - TAB_HEIGHT - 1),
]), CLIP_THICKNESS)
clip = s3d.at(clip, z=8)
s3d.fillet(clip, FILLET_RADIUS, edges="side")
s3d.hole(clip, HOLE_DIAMETER, on=(HOLE_OFFSET - CLIP_WIDTH / 2, -1))
arm = s3d.box("arm", ARM_WIDTH, ARM_THICKNESS, ARM_LENGTH)
arm = s3d.at(arm, x=0, y=CLIP_DEPTH / 2 + ARM_THICKNESS / 2 - 1, z=0)
s3d.chamfer(arm, CHAMFER_DISTANCE, edges="all")
s3d.join(clip, arm)