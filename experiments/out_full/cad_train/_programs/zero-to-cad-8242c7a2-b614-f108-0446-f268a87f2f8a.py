import sand3d as s3d

CHANNEL_LEN = 80.0
STEM_H = 30.0
STEM_W = 20.0
FLANGE_W = 60.0
FLANGE_H = 15.0
WALL_T = 2.0
CHAMFER_SZ = 1.0
VENT_POCKET_W = 20.0
VENT_POCKET_H = 12.0
VENT_POCKET_DEPTH = 5.0
VENT_HOLE_D = 3.0
VENT_HOLE_SPACING = 5.0

outer_profile = s3d.poly([(-FLANGE_W / 2, -(FLANGE_H + STEM_H) / 2), (FLANGE_W / 2, -(FLANGE_H + STEM_H) / 2), (FLANGE_W / 2, FLANGE_H - (FLANGE_H + STEM_H) / 2), (STEM_W / 2, FLANGE_H - (FLANGE_H + STEM_H) / 2), (STEM_W / 2, (FLANGE_H + STEM_H) / 2), (-STEM_W / 2, (FLANGE_H + STEM_H) / 2), (-STEM_W / 2, FLANGE_H - (FLANGE_H + STEM_H) / 2), (-FLANGE_W / 2, FLANGE_H - (FLANGE_H + STEM_H) / 2)])
channel = s3d.extrude("Channel", outer_profile, CHANNEL_LEN)
s3d.chamfer(channel, CHAMFER_SZ, edges="top")
inner_profile = s3d.poly([(-FLANGE_W / 2 + WALL_T, -(FLANGE_H + STEM_H) / 2 + WALL_T), (FLANGE_W / 2 - WALL_T, -(FLANGE_H + STEM_H) / 2 + WALL_T), (FLANGE_W / 2 - WALL_T, FLANGE_H - (FLANGE_H + STEM_H) / 2 - WALL_T), (STEM_W / 2 - WALL_T, FLANGE_H - (FLANGE_H + STEM_H) / 2 - WALL_T), (STEM_W / 2 - WALL_T, (FLANGE_H + STEM_H) / 2 - WALL_T), (-STEM_W / 2 + WALL_T, (FLANGE_H + STEM_H) / 2 - WALL_T), (-STEM_W / 2 + WALL_T, FLANGE_H - (FLANGE_H + STEM_H) / 2 - WALL_T), (-FLANGE_W / 2 + WALL_T, FLANGE_H - (FLANGE_H + STEM_H) / 2 - WALL_T)])
cavity = s3d.extrude("Cavity", inner_profile, CHANNEL_LEN - 2 * WALL_T)
s3d.at(cavity, z=WALL_T)
s3d.cut(channel, cavity)
pocket_frame = s3d.Frame((FLANGE_W / 2, FLANGE_H / 2 - (FLANGE_H + STEM_H) / 2, CHANNEL_LEN / 2), normal=(-1, 0, 0), up=(0, 0, 1))
pocket = s3d.extrude("Vent pocket", s3d.rect(VENT_POCKET_W, VENT_POCKET_H), VENT_POCKET_DEPTH, on=pocket_frame)
s3d.cut(channel, pocket)
hole_frame = s3d.Frame((FLANGE_W / 2, FLANGE_H / 2 - (FLANGE_H + STEM_H) / 2, CHANNEL_LEN / 2), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(channel, VENT_HOLE_D, depth=WALL_T + VENT_POCKET_DEPTH + 2 * WALL_T, on=s3d.grid(5, 1, VENT_HOLE_SPACING, on=hole_frame))