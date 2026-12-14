import sand3d as s3d

BRACKET_LENGTH = 80
BRACKET_WIDTH = 40
BRACKET_THICKNESS = 6
WALL_THICKNESS = 2
PCB_LENGTH = 50
PCB_WIDTH = 30
PCB_DEPTH = 4
STUD_HOLE_DIAMETER = 5.5
STUD_OFFSET_FROM_EDGE = 10
STUD_SPACING = 20
FILLET_RADIUS = 2
RIB_WIDTH = 6
RIB_HEIGHT = 3
RIB_SPACING = 15

pocket_length = PCB_LENGTH + 2 * WALL_THICKNESS
pocket_width = PCB_WIDTH + 2 * WALL_THICKNESS
stud_x = -BRACKET_LENGTH / 2 + STUD_OFFSET_FROM_EDGE
rib_length = BRACKET_LENGTH - 2 * WALL_THICKNESS
n_ribs = int((BRACKET_WIDTH - 2 * WALL_THICKNESS) // RIB_SPACING) + 1

base = s3d.extrude("bracket", s3d.rect(BRACKET_LENGTH, BRACKET_WIDTH, r=FILLET_RADIUS), BRACKET_THICKNESS)
s3d.pocket(base, s3d.rect(pocket_length, pocket_width, r=FILLET_RADIUS), depth=PCB_DEPTH, on=base.face("bottom"))
s3d.hole(base, STUD_HOLE_DIAMETER, on=[(stud_x, -STUD_SPACING), (stud_x, 0), (stud_x, STUD_SPACING)])
ribs = s3d.at(s3d.box("rib", rib_length, RIB_WIDTH, RIB_HEIGHT), on=s3d.grid(1, n_ribs, 0, RIB_SPACING))
s3d.join(base, ribs)
