import sand3d as s3d
import math
BASE_SIDE = 80.0
PLATE_THICKNESS = 10.0
HOLE_DIAMETER = 8.0
BOSS_RADIUS = 12.0
BOSS_HEIGHT = 15.0
CHAMFER_SIZE = 3.0
RIB_THICKNESS = 4.0
RIB_WIDTH = 5.0
RIB_OFFSET = 6.0
base_radius = BASE_SIDE / (2 * math.sin(math.radians(60)))
polygon_vertex_radius = base_radius / 2
base = s3d.extrude("Base", [(0, polygon_vertex_radius), (-polygon_vertex_radius * math.sin(math.radians(60)), -polygon_vertex_radius * math.cos(math.radians(60))), (polygon_vertex_radius * math.sin(math.radians(60)), -polygon_vertex_radius * math.cos(math.radians(60)))], PLATE_THICKNESS)
s3d.chamfer(base, CHAMFER_SIZE)
boss = s3d.at(s3d.cylinder("Boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
rib_length = BASE_SIDE - 2 * RIB_OFFSET
ribs = s3d.at(s3d.extrude("Rib", s3d.rect(RIB_WIDTH, rib_length), RIB_THICKNESS), z=PLATE_THICKNESS)
ribs = s3d.at(ribs, on=s3d.ring(3, 0, angle=360))
s3d.join(base, boss, ribs)