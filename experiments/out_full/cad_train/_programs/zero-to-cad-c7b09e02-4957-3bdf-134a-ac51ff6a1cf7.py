import sand3d as s3d

COVER_LENGTH = 80.0
COVER_WIDTH = 60.0
COVER_THICKNESS = 10.0
WALL_THICKNESS = 2.0
PCB_LENGTH = 60.0
PCB_WIDTH = 40.0
PCB_DEPTH = 3.0
CORNER_CHAMFER = 1.0
HOLE_DIAMETER = 4.0
HOLE_OFFSET = 5.0
RIB_HEIGHT = 4.0
RIB_WIDTH = 5.0
RIB_SPACING = 10.0

cover = s3d.extrude("Cover", s3d.rect(COVER_LENGTH, COVER_WIDTH), COVER_THICKNESS)
s3d.chamfer(cover, CORNER_CHAMFER, edges="top")
rib_count = int((COVER_LENGTH - 2 * WALL_THICKNESS) / RIB_SPACING) + 1
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, COVER_WIDTH - 2 * WALL_THICKNESS, RIB_HEIGHT), on=s3d.grid(rib_count, 1, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(cover, ribs)
s3d.pocket(cover, s3d.rect(PCB_LENGTH, PCB_WIDTH), depth=PCB_DEPTH)
hole_x = (COVER_LENGTH - 2 * HOLE_OFFSET) / 2
hole_y = (COVER_WIDTH - 2 * HOLE_OFFSET) / 2
s3d.hole(cover, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * hole_x, 2 * hole_y))