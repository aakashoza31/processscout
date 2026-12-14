import sand3d as s3d

LENGTH = 80.0
WIDTH = 30.0
HEIGHT = 15.0
WALL_THICKNESS = 3.0
CHAMFER_SIZE = 0.5
VENT_SLOT_WIDTH = 2.0
VENT_SLOT_HEIGHT = 6.0
VENT_SPACING = 10.0
EDGE_MARGIN = 10.0

body = s3d.box("Ventilated enclosure", WIDTH, HEIGHT, LENGTH)
s3d.chamfer(body, CHAMFER_SIZE)
cavity = s3d.box("Cavity cutter", WIDTH - 2 * WALL_THICKNESS, HEIGHT - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS)
s3d.cut(body, cavity)
side_plus = s3d.Frame((0, HEIGHT / 2, LENGTH / 2), normal=(0, 1, 0), up=(0, 0, 1))
side_minus = s3d.Frame((0, -HEIGHT / 2, LENGTH / 2), normal=(0, -1, 0), up=(0, 0, 1))
vent_tool = s3d.extrude("Vent cutter", s3d.rect(VENT_SLOT_WIDTH, VENT_SLOT_HEIGHT), WALL_THICKNESS + 1.0, both=True)
plus_vents = s3d.at(s3d.copy(vent_tool), on=s3d.grid(1, 7, 0, VENT_SPACING, on=side_plus))
minus_vents = s3d.at(vent_tool, on=s3d.grid(1, 7, 0, VENT_SPACING, on=side_minus))
s3d.cut(body, plus_vents, minus_vents)