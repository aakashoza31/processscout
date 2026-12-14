import sand3d as s3d
import math

LARGE_DIAMETER = 80.0
SMALL_DIAMETER = 40.0
HEIGHT = 100.0
WALL_THICKNESS = 3.0
CHAMFER_DISTANCE = 2.0
TAPPED_HOLE_DIAMETER = 10.0
POCKET_WIDTH = 20.0
POCKET_HEIGHT = 30.0
POCKET_DEPTH = 2.0

large_radius = LARGE_DIAMETER / 2
small_radius = SMALL_DIAMETER / 2
slope = (large_radius - small_radius) / HEIGHT
inner_radius_offset = WALL_THICKNESS * math.sqrt(1 + slope**2)
outer = s3d.revolve("Conical shell", [(0, 0), (large_radius - slope * CHAMFER_DISTANCE - CHAMFER_DISTANCE, 0), (large_radius - slope * CHAMFER_DISTANCE, CHAMFER_DISTANCE), (small_radius, HEIGHT), (0, HEIGHT)])
inner_bottom_z = WALL_THICKNESS
inner_top_z = HEIGHT - WALL_THICKNESS
inner_bottom_radius = large_radius - slope * inner_bottom_z - inner_radius_offset
inner_top_radius = large_radius - slope * inner_top_z - inner_radius_offset
cavity = s3d.revolve("Inner cavity", [(0, inner_bottom_z), (inner_bottom_radius, inner_bottom_z), (inner_top_radius, inner_top_z), (0, inner_top_z)])
s3d.cut(outer, cavity)
pocket = s3d.at(s3d.box("Bottom pocket", POCKET_WIDTH, POCKET_HEIGHT, POCKET_DEPTH + WALL_THICKNESS), z=0)
s3d.cut(outer, pocket)
s3d.hole(outer, TAPPED_HOLE_DIAMETER)
s3d.chamfer(outer, CHAMFER_DISTANCE, edges="bottom")