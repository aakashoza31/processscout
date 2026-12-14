import sand3d as s3d

SIDE = 50.8
WALL = 2.54
TUBE_OUTER_RADIUS = 7.62
TUBE_WALL = 1.27
TUBE_INNER_RADIUS = TUBE_OUTER_RADIUS - TUBE_WALL
STUD_RADIUS = 6.35
STUD_HEIGHT = 5.08
GRID_OFFSET = 12.7
TUBE_HEIGHT = SIDE - WALL

body = s3d.box("body", SIDE, SIDE, SIDE)
s3d.shell(body, WALL, open="top")
tubes = s3d.at(s3d.tube("tube", 2 * TUBE_OUTER_RADIUS, 2 * TUBE_INNER_RADIUS, TUBE_HEIGHT), on=s3d.grid(2, 2, SIDE - 2 * GRID_OFFSET, SIDE - 2 * GRID_OFFSET), z=WALL)
studs = s3d.at(s3d.cylinder("stud", 2 * STUD_RADIUS, STUD_HEIGHT), on=s3d.grid(2, 2, SIDE - 2 * GRID_OFFSET, SIDE - 2 * GRID_OFFSET), z=-STUD_HEIGHT)
s3d.join(body, tubes, studs)