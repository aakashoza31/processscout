import sand3d as s3d

COVER_DIAMETER = 80.0
COVER_THICKNESS = 6.0
WALL_THICKNESS = 2.0
LIP_EXTENSION = 3.0
LIP_HEIGHT = 2.0
SCREW_HOLE_DIAMETER = 5.0
SCREW_HOLE_GRID = 30.0
EDGE_CHAMFER = 0.5
VENT_SLOT_WIDTH = 2.0
VENT_SLOT_LENGTH = 10.0
VENT_SLOT_SPACING = 12.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = COVER_THICKNESS

cover = s3d.extrude("cover", s3d.circle(COVER_DIAMETER), WALL_THICKNESS)
wall = s3d.at(s3d.extrude("wall", s3d.circle(COVER_DIAMETER), COVER_THICKNESS - WALL_THICKNESS), z=WALL_THICKNESS)
wall = s3d.cut(wall, s3d.at(s3d.cylinder("wall core", COVER_DIAMETER - 2 * WALL_THICKNESS, COVER_THICKNESS), z=WALL_THICKNESS))
s3d.join(cover, wall)
lip = s3d.extrude("lip", s3d.circle(COVER_DIAMETER + 2 * LIP_EXTENSION + 3), LIP_HEIGHT)
lip = s3d.cut(lip, s3d.cylinder("lip core", COVER_DIAMETER, LIP_HEIGHT))
s3d.join(cover, lip)
s3d.hole(cover, SCREW_HOLE_DIAMETER, on=s3d.grid(2, 2, SCREW_HOLE_GRID, SCREW_HOLE_GRID))
