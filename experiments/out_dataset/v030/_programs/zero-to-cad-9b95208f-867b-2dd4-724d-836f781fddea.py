import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 80
BLOCK_HEIGHT = 60
WALL_THICKNESS = 5
CHAMFER_DISTANCE = 2
MOUNT_HOLE_DIAMETER = 8
BOSS_DIAMETER = 20
BOSS_HEIGHT = 30

hex_frame = s3d.Frame().turn(rz=30)
outer_radius = HEX_FLAT_TO_FLAT / math.cos(math.radians(30)) / 2
body = s3d.extrude("HexBlock", s3d.polygon(6, outer_radius * 2), BLOCK_HEIGHT, on=hex_frame)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")
inner_flat = HEX_FLAT_TO_FLAT - 2 * WALL_THICKNESS
cavity = s3d.extrude("Cavity", s3d.polygon(6, inner_flat / math.cos(math.radians(30))), BLOCK_HEIGHT - 2 * WALL_THICKNESS, on=hex_frame)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
boss = s3d.cylinder("Boss", BOSS_DIAMETER, BOSS_HEIGHT)
boss = s3d.at(boss, z=BLOCK_HEIGHT)
s3d.chamfer(boss, CHAMFER_DISTANCE, edges="top")
s3d.join(body, boss)
s3d.hole(body, MOUNT_HOLE_DIAMETER, depth=BLOCK_HEIGHT + BOSS_HEIGHT + WALL_THICKNESS + 2, on=s3d.ring(6, HEX_FLAT_TO_FLAT / 2))