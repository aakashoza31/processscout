import sand3d as s3d

ENCLOSURE_WIDTH = 80.0
ENCLOSURE_HEIGHT = 60.0
ENCLOSURE_DEPTH = 30.0
WALL_THICKNESS = 3.0
BOSS_DIAMETER = 20.0
BOSS_OFFSET_Y = 10.0
VENT_HOLE_DIAMETER = 5.0
VENT_ROWS = 4
VENT_COLS = 6
VENT_SPACING = VENT_HOLE_DIAMETER + 2.0
STUD_DIAMETER = 8.0
STUD_HEIGHT = 12.0
STUD_SPACING = 20.0
STUD_OFFSET_X = 15.0
STUD_OFFSET_Y = 15.0
CHAMFER_SIZE = 1.0

inner_width = ENCLOSURE_WIDTH - 2 * WALL_THICKNESS
inner_height = ENCLOSURE_HEIGHT - 2 * WALL_THICKNESS
inner_depth = ENCLOSURE_DEPTH - 2 * WALL_THICKNESS
boss_y = ENCLOSURE_HEIGHT / 2 - BOSS_OFFSET_Y - BOSS_DIAMETER / 2
outer = s3d.box("Enclosure", ENCLOSURE_WIDTH, ENCLOSURE_HEIGHT, ENCLOSURE_DEPTH)
cavity = s3d.at(s3d.box("Cavity", inner_width, inner_height, inner_depth), z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.chamfer(outer, CHAMFER_SIZE, angle=45)
boss = s3d.at(s3d.cylinder("Internal boss", BOSS_DIAMETER, ENCLOSURE_DEPTH), y=boss_y)
s3d.join(outer, boss)
vent_frames = s3d.grid(VENT_COLS, VENT_ROWS, VENT_SPACING, VENT_SPACING)
s3d.hole(outer, VENT_HOLE_DIAMETER, on=vent_frames)
studs = s3d.at(s3d.cylinder("Mounting stud", STUD_DIAMETER, STUD_HEIGHT), on=s3d.grid(2, 2, ENCLOSURE_WIDTH - 2 * STUD_OFFSET_X, ENCLOSURE_HEIGHT - 2 * STUD_OFFSET_Y))
s3d.join(outer, studs)