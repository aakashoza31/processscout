import sand3d as s3d
import math

OUTER_RADIUS = 30.0
CONDUIT_LENGTH = 60.0
WALL_THICKNESS = 1.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 3.0
SLOT_WIDTH = 12.0
SLOT_DEPTH = 8.0

APOTHEM = OUTER_RADIUS / 2 * math.cos(math.pi / 6)
INNER_APOTHEM = APOTHEM - WALL_THICKNESS
INNER_RADIUS = INNER_APOTHEM / math.cos(math.pi / 6)
CUTTER_EXTRA = WALL_THICKNESS * 2
CUTTER_LENGTH = CONDUIT_LENGTH + CUTTER_EXTRA
SLOT_CENTER_OFFSET = SLOT_DEPTH / 2 + WALL_THICKNESS

body = s3d.extrude("Conduit", s3d.polygon(6, OUTER_RADIUS), CONDUIT_LENGTH)
cavity = s3d.at(s3d.extrude("Cavity", s3d.polygon(6, INNER_RADIUS * 2), CONDUIT_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(body, cavity)
s3d.chamfer(body, CHAMFER_SIZE, edges="side", angle=30)
# The two opposed transverse bores pass through the complete conduit.
s3d.hole(body, HOLE_DIAMETER, on=s3d.Frame((0, 0, CONDUIT_LENGTH / 2), normal=(1, 0, 0), up=(0, 0, 1)), depth=CUTTER_LENGTH)
# Blind rectangular recess in the +X-facing wall.
slot = s3d.box("Slot tool", SLOT_DEPTH + CUTTER_EXTRA, SLOT_WIDTH, SLOT_DEPTH)
slot = s3d.at(slot, x=APOTHEM - SLOT_DEPTH / 2, y=SLOT_CENTER_OFFSET, z=CONDUIT_LENGTH / 2)
s3d.cut(body, slot)
