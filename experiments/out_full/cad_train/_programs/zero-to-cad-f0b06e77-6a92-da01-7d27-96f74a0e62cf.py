import sand3d as s3d
FRAME_WIDTH = 80
FRAME_HEIGHT = 60
FRAME_THICKNESS = 8
HUB_DIAMETER = 40
HUB_HEIGHT = 20
RIB_THICKNESS = 4
RIB_HEIGHT = HUB_HEIGHT - 2
BOSS_DIAMETER = 12
BOSS_HEIGHT = 12
TAP_HOLE_DIAMETER = 5
CLEARANCE_HOLE_DIAMETER = 6
CHAMFER_DIST = 1
GRID_SPACING = 25
RIB_LENGTH = HUB_DIAMETER / 2 - RIB_THICKNESS / 2
Z_HUB_TOP = FRAME_THICKNESS + HUB_HEIGHT
Z_BOSS_TOP = Z_HUB_TOP + BOSS_HEIGHT
base = s3d.extrude("Base", s3d.rect(FRAME_WIDTH, FRAME_HEIGHT, chamfer=CHAMFER_DIST), FRAME_THICKNESS)
hub = s3d.at(s3d.cylinder("Hub", HUB_DIAMETER, HUB_HEIGHT), z=FRAME_THICKNESS)
s3d.join(base, hub)
def add_rib(angle):
    rib = s3d.box("Rib", RIB_LENGTH, RIB_THICKNESS, RIB_HEIGHT)
    rib = s3d.at(rib, x=RIB_LENGTH / 2, z=FRAME_THICKNESS / 2 + (FRAME_THICKNESS - RIB_HEIGHT) / 2, rz=angle)
    s3d.join(base, rib)
add_rib(0)
add_rib(90)
add_rib(180)
add_rib(270)
boss = s3d.at(s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT), z=Z_HUB_TOP)
s3d.join(base, boss)
s3d.hole(base, TAP_HOLE_DIAMETER, depth=HUB_HEIGHT + BOSS_HEIGHT, on=(0, 0, Z_BOSS_TOP))
s3d.hole(base, CLEARANCE_HOLE_DIAMETER, on=s3d.grid(3, 3, GRID_SPACING, GRID_SPACING))
s3d.chamfer(base, CHAMFER_DIST, edges="Boss.top")