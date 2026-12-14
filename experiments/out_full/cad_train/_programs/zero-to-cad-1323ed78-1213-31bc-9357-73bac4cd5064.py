import sand3d as s3d
OVERALL_LENGTH = 100.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 30.0
WALL_THICKNESS = 4.0
BOSS_WIDTH = 20.0
BOSS_HEIGHT = 12.0
BOSS_DEPTH = 6.0
FILLET_RADIUS = 0.8
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_SPACING = 10.0
RIB_DEPTH = WALL_THICKNESS
RIB_COUNT = int(OVERALL_LENGTH // RIB_SPACING) + 1
channel = s3d.extrude("Channel", s3d.poly([(-20, -15), (20, -15), (20, -11), (-16, -11), (-16, 11), (20, 11), (20, 15), (-20, 15)], fillet=FILLET_RADIUS), OVERALL_LENGTH)
boss = s3d.at(s3d.box("Boss", BOSS_DEPTH, BOSS_WIDTH, BOSS_HEIGHT), x=-13, y=0, z=44)
s3d.join(channel, boss)
rib = s3d.extrude("Rib", s3d.rect(RIB_THICKNESS, RIB_HEIGHT), RIB_DEPTH)
rib_frames = s3d.grid(1, RIB_COUNT, 0, RIB_SPACING, on=s3d.Frame(origin=(-24, 0, 50), normal=(1, 0, 0), up=(0, 0, 1)))
ribs = s3d.at(rib, on=rib_frames)
s3d.join(channel, ribs)