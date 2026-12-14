import sand3d as s3d
OUTER_RADIUS = 30
INNER_CAVITY_RADIUS = 12
BODY_LENGTH = 70
STEP1_HEIGHT = 15
STEP2_HEIGHT = 35
CAVITY_STEP_WIDTH = 2
RIM_CHAMFER = 2
RIM_THICKNESS = 5
MOUNT_HOLE_DIA = 5
MOUNT_HOLE_SPACING = 40
RIB_WIDTH = 4
RIB_THICKNESS = 3
RIB_HEIGHT = 5

body = s3d.cylinder("Body", 2 * OUTER_RADIUS, BODY_LENGTH - STEP2_HEIGHT - RIM_CHAMFER)
body = s3d.at(body, z=STEP2_HEIGHT)
rim = s3d.cone("Rim", 2 * OUTER_RADIUS, RIM_CHAMFER, d2=2 * (OUTER_RADIUS - RIM_CHAMFER))
rim = s3d.at(rim, z=BODY_LENGTH - RIM_CHAMFER)
s3d.join(body, rim)
cavity_depth = BODY_LENGTH - RIM_THICKNESS - STEP2_HEIGHT
cavity = s3d.cylinder("Cavity", 2 * (INNER_CAVITY_RADIUS + 2 * CAVITY_STEP_WIDTH), cavity_depth)
cavity = s3d.at(cavity, z=STEP2_HEIGHT)
s3d.cut(body, cavity)
rib = s3d.box("Rib", RIB_WIDTH, RIB_THICKNESS, RIB_HEIGHT)
rib = s3d.at(rib, x=INNER_CAVITY_RADIUS + RIB_WIDTH, z=STEP2_HEIGHT)
s3d.join(body, rib)
hole_frames = s3d.grid(2, 1, MOUNT_HOLE_SPACING, on=body.face("top"))
s3d.hole(body, MOUNT_HOLE_DIA, depth=BODY_LENGTH - STEP2_HEIGHT, on=hole_frames)
s3d.hole(body, MOUNT_HOLE_DIA, csk=(MOUNT_HOLE_DIA + 2 * RIM_CHAMFER, 90), on=hole_frames)