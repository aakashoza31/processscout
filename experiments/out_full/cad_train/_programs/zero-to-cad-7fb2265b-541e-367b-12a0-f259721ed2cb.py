import sand3d as s3d
import math
HEX_RADIUS = 30.0
CONDUIT_LENGTH = 80.0
WALL_THICKNESS = 1.0
CHAMFER_SIZE = 0.5
SCREW_HOLE_DIAMETER = 3.2
SCREW_HOLE_COUNT = 5
SCREW_PATTERN_RADIUS = 20.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = WALL_THICKNESS * 2 + 0.2
GROOVE_WIDTH = 3.0
GROOVE_DEPTH = 0.4
hex_radius = HEX_RADIUS / 2
apothem = hex_radius * math.cos(math.pi / 6)
inner_radius = (apothem - WALL_THICKNESS) / math.cos(math.pi / 6)
part = s3d.extrude("Conduit", s3d.polygon(6, HEX_RADIUS), CONDUIT_LENGTH)
inner = s3d.at(s3d.extrude("Inner cavity", s3d.polygon(6, inner_radius * 2), CONDUIT_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(part, inner)
s3d.chamfer(part, CHAMFER_SIZE, edges="all")
slot = s3d.at(s3d.box("Slot cutter", SLOT_DEPTH, SLOT_WIDTH, CONDUIT_LENGTH * 0.5), x=apothem - SLOT_DEPTH / 2)
s3d.cut(part, slot)
groove_a = s3d.at(s3d.box("Groove cutter A", GROOVE_WIDTH, GROOVE_DEPTH, CONDUIT_LENGTH * 0.6), y=apothem - GROOVE_DEPTH / 2, z=CONDUIT_LENGTH / 2 - CONDUIT_LENGTH / 4 - CONDUIT_LENGTH * 0.3)
groove_b = s3d.at(s3d.box("Groove cutter B", GROOVE_WIDTH, GROOVE_DEPTH, CONDUIT_LENGTH * 0.6), y=apothem - GROOVE_DEPTH / 2, z=CONDUIT_LENGTH / 2 + CONDUIT_LENGTH / 4 - CONDUIT_LENGTH * 0.3)
s3d.cut(part, groove_a, groove_b)