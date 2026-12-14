import sand3d as s3d
import math

BASE_WIDTH = 70.0
BASE_DEPTH = 30.0
BASE_HEIGHT = 8.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 15.0
FILLET_RADIUS = 2.0
HEX_SOCKET_DEPTH = 6.0
HEX_SOCKET_FLAT = 10.0
INFILL_BAR_THICKNESS = 1.5
INFILL_MARGIN = 2.0

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_HEIGHT)
s3d.fillet(base, FILLET_RADIUS, edges="bottom")
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=BASE_HEIGHT + BOSS_HEIGHT / 2)
s3d.fillet(boss, FILLET_RADIUS, edges="bottom")
s3d.join(base, boss)
rib_length = 2 * (BOSS_RADIUS - INFILL_MARGIN)
rib = s3d.at(s3d.box("Rib", rib_length, INFILL_BAR_THICKNESS, BOSS_HEIGHT), z=BASE_HEIGHT + BOSS_HEIGHT / 2 - BOSS_HEIGHT / 2)
ribs = [s3d.at(s3d.copy(rib), rz=angle) for angle in (0, 60, 120)]
s3d.join(base, ribs)
hex_radius = HEX_SOCKET_FLAT / (2 * math.sqrt(3))
socket = s3d.at(s3d.extrude("Hex socket", s3d.polygon(6, 2 * hex_radius), HEX_SOCKET_DEPTH), z=BASE_HEIGHT + BOSS_HEIGHT - HEX_SOCKET_DEPTH)
s3d.cut(base, socket)