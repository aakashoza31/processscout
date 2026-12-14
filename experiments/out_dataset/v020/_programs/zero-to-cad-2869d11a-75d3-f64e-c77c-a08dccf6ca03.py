import sand3d as s3d
import math

COVER_DIAMETER = 80.0
COVER_THICKNESS = 5.0
SHOULDER_DIAMETER = 100.0
SHOULDER_HEIGHT = 4.0
HEX_PITCH = 12.0
HEX_SIDE = 3.0
HEX_ROWS = 6
HEX_COLS = 8
CHAMFER_SIZE = 0.4
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_RADIUS = 30.0
BOSS_DIAMETER = 10.0
BOSS_HEIGHT = 3.0
TAB_LENGTH = 20.0
TAB_WIDTH = 10.0
TAB_HEIGHT = 5.0

vertical_spacing = HEX_PITCH * math.sqrt(3) / 2
cover = s3d.at(s3d.cylinder("cover", COVER_DIAMETER, COVER_THICKNESS), x=-5)
boss = s3d.at(s3d.cylinder("boss", BOSS_DIAMETER, BOSS_HEIGHT), x=-5, z=COVER_THICKNESS)
shoulder = s3d.at(s3d.cylinder("shoulder", SHOULDER_DIAMETER, SHOULDER_HEIGHT), x=-5, z=COVER_THICKNESS+BOSS_HEIGHT)
base = s3d.join(cover, boss, shoulder)
tab = s3d.extrude("tab", s3d.poly([(-9.6,-5),(9.6,-5),(10.0,-4.6),(10.0,4.6),(9.6,5),(-9.6,5),(-10.0,4.6),(-10.0,-4.6)]), TAB_HEIGHT)
tab = s3d.at(tab, x=45, z=12)
s3d.join(base, tab)
hex_tool = s3d.extrude("hex cutter", s3d.polygon(6, HEX_SIDE), 12)
s3d.cut(base, s3d.at(hex_tool, on=s3d.grid(HEX_COLS, HEX_ROWS, HEX_PITCH, vertical_spacing, stagger=True).move(x=-5, z=5)))
s3d.hole(base, MOUNT_HOLE_DIAMETER, depth=12, on=s3d.ring(4,MOUNT_RADIUS).move(x=-5))