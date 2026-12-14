import sand3d as s3d

TANK_RADIUS = 30.0
TANK_HEIGHT = 80.0
WALL_THICKNESS = 2.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 20.0
RIB_COUNT = 6
VENT_DIAMETER = 10.0
VENT_DEPTH = 5.0
FILLET_RADIUS = 3.0
CLIP_WIDTH = 8.0
CLIP_HEIGHT = 12.0
CLIP_THICKNESS = 2.0
CLIP_OFFSET_Z = 30.0

RIB_Z = TANK_HEIGHT / 2.0
RIB_LENGTH = (TANK_RADIUS - WALL_THICKNESS) + 0.5
CLIP_CENTER_X = TANK_RADIUS + WALL_THICKNESS / 2.0
CLIP_SLOT_WIDTH = CLIP_WIDTH * 0.8
CLIP_SLOT_HEIGHT = CLIP_HEIGHT * 0.2

# Closed tank shell, retaining both end walls.
tank = s3d.cylinder("Tank", TANK_RADIUS * 2, TANK_HEIGHT)
cavity = s3d.at(s3d.cylinder("Cavity", (TANK_RADIUS - WALL_THICKNESS) * 2, TANK_HEIGHT - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(tank, cavity)

# Internal radial ribs.
rib_center = (TANK_RADIUS - WALL_THICKNESS) - RIB_LENGTH / 2
rib = s3d.at(s3d.box("Internal Rib", RIB_LENGTH, RIB_HEIGHT, RIB_THICKNESS), x=rib_center, z=RIB_Z - RIB_THICKNESS / 2)
ribs = s3d.at(rib, on=s3d.ring(RIB_COUNT, 0))
s3d.join(tank, ribs)

# Vent and clip recess in the tank.
s3d.hole(tank, VENT_DIAMETER, depth=VENT_DEPTH, on=s3d.Frame((0, 0, TANK_HEIGHT)))
pocket_tool = s3d.at(s3d.box("Clip Pocket Tool", CLIP_WIDTH, CLIP_HEIGHT, CLIP_THICKNESS), x=CLIP_CENTER_X, z=CLIP_OFFSET_Z - CLIP_THICKNESS / 2)
s3d.cut(tank, pocket_tool)

# Slotted outer clip.
clip = s3d.at(s3d.box("Clip", CLIP_WIDTH, CLIP_HEIGHT, CLIP_THICKNESS), x=CLIP_CENTER_X, z=CLIP_OFFSET_Z)
slot_tool = s3d.at(s3d.box("Clip Slot Tool", CLIP_SLOT_WIDTH, CLIP_SLOT_HEIGHT, CLIP_THICKNESS + WALL_THICKNESS), x=CLIP_CENTER_X, z=CLIP_OFFSET_Z - WALL_THICKNESS / 2)
s3d.cut(clip, slot_tool)
s3d.join(tank, clip)