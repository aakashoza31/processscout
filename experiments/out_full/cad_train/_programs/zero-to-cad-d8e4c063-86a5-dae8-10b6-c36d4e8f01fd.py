import sand3d as s3d

BASE_WIDTH = 70.0
BASE_DEPTH = 30.0
SHEET_THICKNESS = 2.0
CLIP_LENGTH = 60.0
CLIP_LEG_WIDTH = 10.0
CLIP_HEIGHT = 30.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 40.0
RIB_LENGTH_FACTOR = 0.4

base = s3d.box("base", BASE_WIDTH, BASE_DEPTH, SHEET_THICKNESS)
base = s3d.at(base, y=-15, z=13)
web = s3d.box("clip web", SHEET_THICKNESS, CLIP_LENGTH, CLIP_HEIGHT)
web = s3d.at(web, y=0, z=0)
top_leg = s3d.box("clip top leg", CLIP_LEG_WIDTH, CLIP_LENGTH, SHEET_THICKNESS)
top_leg = s3d.at(top_leg, x=-6, y=0, z=28)
bottom_leg = s3d.box("clip bottom leg", CLIP_LEG_WIDTH, CLIP_LENGTH, SHEET_THICKNESS)
bottom_leg = s3d.at(bottom_leg, x=-6, y=0, z=0)
s3d.join(web, top_leg, bottom_leg)
s3d.join(base, web)
s3d.hole(base, MOUNT_HOLE_DIAMETER, on=[(-MOUNT_HOLE_SPACING/2, -15), (MOUNT_HOLE_SPACING/2, -15)])
rib = s3d.box("reinforcing rib", SHEET_THICKNESS, CLIP_LENGTH * RIB_LENGTH_FACTOR, CLIP_HEIGHT - 2*SHEET_THICKNESS)
rib = s3d.at(rib, x=1, y=-15, z=0)
s3d.join(base, rib)