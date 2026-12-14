import sand3d as s3d
import math

HEX_RADIUS = 16.89
HEX_HALF_FLAT = 8.44
HEX_Y = 14.63
BODY_DEPTH = 10.414
BOSS_RADIUS = 4.23
BOSS_DEPTH = 6.096
BOSS_LOCAL_X = -4.22
BOSS_Z = 5.03

body = s3d.extrude("hexagonal body", s3d.poly([(0, HEX_Y), (HEX_HALF_FLAT, HEX_Y), (HEX_RADIUS, 0), (HEX_HALF_FLAT, -HEX_Y), (-HEX_HALF_FLAT, -HEX_Y), (-HEX_RADIUS, 0)]), BODY_DEPTH)
edge_dx = HEX_HALF_FLAT - HEX_RADIUS
edge_dy = -HEX_Y
edge_length = math.hypot(edge_dx, edge_dy)
tangent_x = edge_dx / edge_length
tangent_y = edge_dy / edge_length
outward_x = tangent_y
outward_y = -tangent_x
side_mid_x = (HEX_RADIUS + HEX_HALF_FLAT) / 2
side_mid_y = -HEX_Y / 2
center_x = side_mid_x + tangent_x * BOSS_LOCAL_X + outward_x * BOSS_DEPTH / 2
center_y = side_mid_y + tangent_y * BOSS_LOCAL_X + outward_y * BOSS_DEPTH / 2
angle = math.atan2(outward_x, outward_y)
boss = s3d.cylinder("boss", BOSS_RADIUS * 2, BOSS_DEPTH)
boss = s3d.at(boss, x=center_x - outward_x * BOSS_DEPTH / 2, y=center_y - outward_y * BOSS_DEPTH / 2, z=BOSS_Z - math.cos(angle) * BOSS_DEPTH / 2, ry=math.degrees(angle))
s3d.join(body, boss)