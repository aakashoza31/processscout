import sand3d as s3d

LUG_WIDTH = 80.0
LUG_LENGTH = 60.0
LUG_THICKNESS = 8.0
LUG_CORNER_RADIUS = 4.0
MOUNT_HOLE_DIA = 12.0
MOUNT_HOLE_CENTER_Y = 0.0
HINGE_PIN_DIA = 6.0
HINGE_PIN_LENGTH = 30.0
HINGE_PIN_FILLET = 1.5
CLIP_WALL_THICKNESS = 4.0
CLIP_HEIGHT = 22.0
CLIP_THICKNESS = 6.0
CLIP_CLEARANCE = 0.5
SLOT_DEPTH = 2.0
SLOT_WIDTH = 3.0
RIB_WIDTH = 12.0
RIB_EXTRA = 2.0

lug = s3d.at(s3d.extrude("lug", s3d.rect(LUG_WIDTH, LUG_LENGTH, r=LUG_CORNER_RADIUS), LUG_THICKNESS), y=10)
s3d.hole(lug, MOUNT_HOLE_DIA, on=(0, MOUNT_HOLE_CENTER_Y + 10))
rib = s3d.at(s3d.box("rib", RIB_WIDTH, LUG_LENGTH - 20, LUG_THICKNESS + RIB_EXTRA), y=10, z=LUG_THICKNESS - RIB_EXTRA / 2)
pin = s3d.at(s3d.cylinder("hinge pin", HINGE_PIN_DIA, HINGE_PIN_LENGTH), x=0, y=-10, z=LUG_THICKNESS / 2, rx=90)
clip_x = LUG_WIDTH / 2 - CLIP_WALL_THICKNESS
clip_y = -LUG_LENGTH / 2 + 20
clip_z = LUG_THICKNESS / 2 + CLIP_THICKNESS / 2
clip = s3d.at(s3d.box("clip", CLIP_WALL_THICKNESS * 2, CLIP_HEIGHT, CLIP_THICKNESS), x=clip_x, y=clip_y, z=clip_z)
s3d.hole(clip, HINGE_PIN_DIA + 2 * CLIP_CLEARANCE, on=(clip_x, clip_y))
slot = s3d.at(s3d.box("slot cutter", SLOT_WIDTH, SLOT_DEPTH, CLIP_THICKNESS), x=clip_x - CLIP_WALL_THICKNESS, y=clip_y, z=clip_z)
s3d.cut(clip, slot)
s3d.join(lug, rib, pin, clip)