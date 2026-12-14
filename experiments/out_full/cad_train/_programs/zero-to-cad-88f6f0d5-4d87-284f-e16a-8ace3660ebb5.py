import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 80.0
WALL_THICKNESS = 2.0
PIPE_LENGTH = 80.0
HOLE_DIAMETER = 4.5
CHAMFER = 1.0
SLOT_WIDTH = 10.0
SLOT_HEIGHT = 8.0

vertex_radius = HEX_FLAT_TO_FLAT / (2 * math.cos(math.radians(30)))
inner_radius = vertex_radius - WALL_THICKNESS
inner_vertex_radius = vertex_radius - WALL_THICKNESS / math.cos(math.radians(30))
outer = s3d.extrude("outer_hex", s3d.polygon(6, 2 * vertex_radius), PIPE_LENGTH)
cavity = s3d.at(s3d.extrude("cavity", s3d.polygon(6, 2 * inner_vertex_radius), PIPE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.hole(outer, HOLE_DIAMETER, on=s3d.grid(3, 4, inner_radius / 2, inner_radius * 0.4), depth=PIPE_LENGTH)
slot = s3d.at(s3d.box("side_slot", 3 * WALL_THICKNESS, SLOT_WIDTH, SLOT_HEIGHT), x=vertex_radius * math.cos(math.radians(30)) - WALL_THICKNESS / 2, z=PIPE_LENGTH / 2 - SLOT_HEIGHT / 2)
s3d.cut(outer, slot)
s3d.chamfer(outer, CHAMFER, angle=30)