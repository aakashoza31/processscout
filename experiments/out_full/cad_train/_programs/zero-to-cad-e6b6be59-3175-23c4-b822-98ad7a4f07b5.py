import sand3d as s3d

CLIP_LENGTH = 80.0
CLIP_WIDTH = 20.0
CLIP_THICKNESS = 6.0
TIP_RADIUS = 5.0
SNAP_ARM_OFFSET = 20.0
SNAP_ARM_WIDTH = 8.0
SNAP_ARM_LENGTH = 12.0
SNAP_ARM_THICKNESS = 2.0
SNAP_HOOK_RADIUS = 2.0
RIB_COUNT = 3
RIB_WIDTH = 2.0
RIB_HEIGHT = 4.0
CHAMFER_SIZE = 0.5

body_profile = s3d.poly([(-40, -6), (35, -6), s3d.arc(center=(37.5, -3.5), r=3.54, start=225, end=405), (40, -1), (40, 0), (-40, 0)])
body = s3d.extrude("Clip", body_profile, CLIP_WIDTH)
arm_profile = s3d.poly([(-20, 0), (-20, 8), (-10, 8), s3d.arc(center=(-9, 7), r=1.41, start=135, end=-45), (-8, 6), (-18, 0)])
arm = s3d.extrude("SnapArm", arm_profile, CLIP_WIDTH)
s3d.join(body, arm)
s3d.chamfer(body, CHAMFER_SIZE, edges="top")
rib_spacing = (CLIP_LENGTH - 2 * TIP_RADIUS) / (RIB_COUNT + 1)
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, RIB_HEIGHT), CLIP_WIDTH), on=s3d.grid(RIB_COUNT, 1, rib_spacing).move(x=0, y=-6))
s3d.join(body, ribs)