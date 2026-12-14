import sand3d as s3d

CASE_LENGTH = 80.0
CASE_WIDTH = 50.0
CASE_HEIGHT = 25.0
WALL_THICKNESS = 2.0
LID_THICKNESS = 3.0
SNAP_TONGUE_HEIGHT = 2.0
SNAP_TONGUE_THICKNESS = 1.0
CHAMFER_SIZE = 0.5
HOLE_DIAMETER = 2.0
HOLE_OFFSET = 5.0

open_width = CASE_WIDTH - 2 * WALL_THICKNESS
open_height = CASE_HEIGHT - 2 * WALL_THICKNESS
inner_radius = (CASE_WIDTH / 2) - WALL_THICKNESS
outer_radius = inner_radius + LID_THICKNESS
lid_height = CASE_HEIGHT - 2 * WALL_THICKNESS
lid_x = (CASE_LENGTH / 2) - WALL_THICKNESS

case = s3d.box("Case", CASE_LENGTH, CASE_WIDTH, CASE_HEIGHT)
cavity = s3d.box("Cavity cutter", CASE_LENGTH - 2 * WALL_THICKNESS, CASE_WIDTH - 2 * WALL_THICKNESS, CASE_HEIGHT - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(case, cavity)
opening = s3d.box("Front opening cutter", WALL_THICKNESS + 2 * CHAMFER_SIZE, open_width, open_height)
opening = s3d.at(opening, x=CASE_LENGTH / 2 - WALL_THICKNESS / 2, z=WALL_THICKNESS)
s3d.cut(case, opening)
lid = s3d.revolve("Lid", [(inner_radius, 0), (inner_radius, lid_height), (outer_radius, lid_height), (outer_radius + SNAP_TONGUE_THICKNESS, lid_height), (outer_radius + SNAP_TONGUE_THICKNESS, lid_height - SNAP_TONGUE_HEIGHT), (outer_radius, lid_height - SNAP_TONGUE_HEIGHT), (outer_radius, 0)])
lid = s3d.at(lid, x=lid_x)
s3d.join(case, lid)