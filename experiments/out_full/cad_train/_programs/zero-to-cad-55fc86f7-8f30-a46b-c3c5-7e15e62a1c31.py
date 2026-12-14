import sand3d as s3d
import math
BASE_WIDTH = 80.0
BASE_DEPTH = 50.0
BASE_THICKNESS = 5.0
BASE_CORNER_RADIUS = 4.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_SPACING_X = 60.0
MOUNT_HOLE_SPACING_Y = 30.0
TURRET_RADIUS = 15.0
TURRET_HEIGHT = 30.0
CLIP_THICKNESS = 4.0
CLIP_WIDTH = 6.0
CLIP_TAB_HEIGHT = 8.0
CLIP_TAB_WIDTH = 5.0
CLIP_FLEX_RADIUS = 2.0
THREAD_HOLE_DIA = 4.0
THREAD_HOLE_DEPTH = 20.0
COUNTERSINK_ANGLE = 82
offset = 0.01
clip_clearance = 0.2
base = s3d.extrude("Base", s3d.rect(BASE_WIDTH, BASE_DEPTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
turret = s3d.at(s3d.cylinder("Turret", 2 * TURRET_RADIUS, TURRET_HEIGHT), z=BASE_THICKNESS)
base = s3d.join(base, turret)
clip_z = BASE_THICKNESS + TURRET_HEIGHT - offset
clip = s3d.extrude("Clip", s3d.circle(2 * (TURRET_RADIUS + CLIP_WIDTH)), CLIP_THICKNESS)
clip = s3d.hole(clip, 2 * TURRET_RADIUS, depth=CLIP_THICKNESS + clip_clearance)
tab = s3d.at(s3d.box("ClipTab", CLIP_TAB_WIDTH, CLIP_TAB_HEIGHT, CLIP_THICKNESS), x=TURRET_RADIUS + CLIP_WIDTH, z=clip_z)
clip = s3d.join(clip, tab)
notch = s3d.at(s3d.cylinder("FlexNotch", 2 * CLIP_FLEX_RADIUS, CLIP_THICKNESS + clip_clearance), x=TURRET_RADIUS + CLIP_WIDTH - CLIP_TAB_WIDTH / 2, z=clip_z - clip_clearance / 2)
clip = s3d.cut(clip, notch)
clip = s3d.at(clip, z=clip_z)
base = s3d.join(base, clip)
base = s3d.hole(base, MOUNT_HOLE_DIA, on=s3d.grid(2, 2, MOUNT_HOLE_SPACING_X, MOUNT_HOLE_SPACING_Y))
base = s3d.hole(base, THREAD_HOLE_DIA, csk=(THREAD_HOLE_DEPTH, COUNTERSINK_ANGLE))