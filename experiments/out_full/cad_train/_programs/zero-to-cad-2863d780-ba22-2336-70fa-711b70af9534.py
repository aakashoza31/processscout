import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_OUTER_THICKNESS = 8.0
WALL_THICKNESS = 1.5
OCTAGON_RADIUS = 5.0
HOLE_ROWS = 4
HOLE_COLS = 5
HOLE_SPACING_X = 12.0
HOLE_SPACING_Y = 10.0
CHAMFER_DISTANCE = 0.8
RIB_WIDTH = 6.0
RIB_HEIGHT = 3.0
RIB_SPACING = 15.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_HOLE_OFFSET = 10.0

inner_length = COVER_LENGTH - 2 * WALL_THICKNESS
inner_width = COVER_WIDTH - 2 * WALL_THICKNESS
inner_thickness = COVER_OUTER_THICKNESS - 2 * WALL_THICKNESS
cover = s3d.box("ShellCover", COVER_LENGTH, COVER_WIDTH, COVER_OUTER_THICKNESS)
cavity = s3d.at(s3d.box("Cavity", inner_length, inner_width, inner_thickness), z=COVER_OUTER_THICKNESS / 2 - WALL_THICKNESS)
s3d.cut(cover, cavity)
s3d.chamfer(cover, CHAMFER_DISTANCE, edges="bottom")

center_rib = s3d.at(s3d.box("CenterRib", RIB_WIDTH, COVER_WIDTH, RIB_HEIGHT), z=COVER_OUTER_THICKNESS / 2 + RIB_HEIGHT / 2)
s3d.join(cover, center_rib)
side_ribs = s3d.at(s3d.box("Ribs", RIB_WIDTH, COVER_WIDTH, RIB_HEIGHT), on=s3d.grid(4, 1, RIB_SPACING).move(x=-MOUNT_HOLE_OFFSET / 4), z=RIB_HEIGHT)
s3d.join(cover, side_ribs)

vents = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING_X, HOLE_SPACING_Y)
vent_tool = s3d.at(s3d.extrude("OctagonCutter", s3d.polygon(8, OCTAGON_RADIUS), COVER_OUTER_THICKNESS + 2 * WALL_THICKNESS), z=-WALL_THICKNESS)
s3d.cut(cover, s3d.at(vent_tool, on=vents))
mounts = s3d.grid(2, 2, COVER_LENGTH - 2 * MOUNT_HOLE_OFFSET, COVER_WIDTH - 2 * MOUNT_HOLE_OFFSET)
s3d.hole(cover, MOUNT_HOLE_DIAMETER, on=mounts, depth=COVER_OUTER_THICKNESS)