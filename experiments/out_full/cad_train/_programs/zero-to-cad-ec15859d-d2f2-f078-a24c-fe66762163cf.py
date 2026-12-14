import sand3d as s3d
import math

HEX_FLAT_TO_FLAT = 60.0
TUBE_LENGTH = 80.0
WALL_THICKNESS = 3.0
VERTEX_FILLET = 4.0
CLEARANCE_HOLE_DIAMETER = 20.0
SLOT_WIDTH = 12.0
SLOT_LENGTH = 25.0
SLOT_DEPTH = WALL_THICKNESS + 1.0
OUTER_RADIUS = HEX_FLAT_TO_FLAT / 2
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS / math.cos(math.pi / 6)
CUTTER_EXTRA_DEPTH = WALL_THICKNESS
CUTTER_HEIGHT = TUBE_LENGTH + 2 * WALL_THICKNESS
CUTTER_RADIUS = OUTER_RADIUS + WALL_THICKNESS
BEVEL_SEGMENTS = 8
POLYGON_SIDES = 6

outer = s3d.extrude("HexTube", s3d.polygon(POLYGON_SIDES, 2 * OUTER_RADIUS), TUBE_LENGTH)
s3d.chamfer(outer, VERTEX_FILLET, edges="side")
inner = s3d.at(s3d.extrude("Cavity", s3d.polygon(POLYGON_SIDES, 2 * INNER_RADIUS), TUBE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.chamfer(inner, VERTEX_FILLET, edges="side")
s3d.cut(outer, inner)
s3d.hole(outer, CLEARANCE_HOLE_DIAMETER)
slot_tool = s3d.extrude("Slot", s3d.rect(SLOT_DEPTH + 2 * CUTTER_EXTRA_DEPTH, SLOT_LENGTH), SLOT_WIDTH, both=True)
slot_tool = s3d.at(slot_tool, x=(OUTER_RADIUS * math.cos(math.pi / 6) - SLOT_DEPTH / 2 + CUTTER_EXTRA_DEPTH) * math.cos(math.pi / 6), y=(OUTER_RADIUS * math.cos(math.pi / 6) - SLOT_DEPTH / 2 + CUTTER_EXTRA_DEPTH) * math.sin(math.pi / 6), z=TUBE_LENGTH / 2, rz=30)
s3d.cut(outer, slot_tool)