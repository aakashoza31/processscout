import sand3d as s3d
HUB_DIAMETER = 60.0
HUB_LENGTH = 30.0
HEX_FLAT_TO_FLAT = 10.0
HEX_THICKNESS = 5.0
HELIX_PITCH = 10.0
CLEARANCE = 0.5
CHAMFER_DISTANCE = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_SPACING = 30.0
BOSS_RADIUS = 8.0
BOSS_HEIGHT = 5.0
RIB_WIDTH = 6.0
RIB_HEIGHT = 8.0
RIB_DEPTH = 2.0
HEX_RADIUS = HEX_FLAT_TO_FLAT / (2 * 0.866)
HOLE_PATH_RADIUS = HUB_DIAMETER / 2 - HEX_RADIUS - CLEARANCE
hub = s3d.cylinder("hub", HUB_DIAMETER, HUB_LENGTH)
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=HUB_LENGTH)
s3d.join(hub, boss)
helix_path = s3d.helix(2 * HOLE_PATH_RADIUS, HELIX_PITCH, HUB_LENGTH)
cutter = s3d.sweep("helical hex cutter", s3d.polygon(6, HEX_RADIUS), helix_path)
s3d.cut(hub, cutter)
s3d.chamfer(hub, CHAMFER_DISTANCE, edges="top bottom", angle=30)
s3d.hole(hub, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_SPACING))