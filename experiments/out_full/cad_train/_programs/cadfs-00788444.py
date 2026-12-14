import sand3d as s3d

PLATE_WIDTH = 76.2
PLATE_HEIGHT = 76.2
OUTER_RADIUS = 27.94
INNER_RADIUS = 14.14
PLATE_THICKNESS = 25.4
BOSS_DEPTH = 50.8
OFFSET = 25.4
CENTER_X = 5.9
CENTER_Y = -10.72
PLATE_CENTER_X = (43.76 + -32.44) / 2
PLATE_CENTER_Y = (30.27 + -45.93) / 2

opening_x = CENTER_X - PLATE_CENTER_X
opening_y = CENTER_Y - PLATE_CENTER_Y
plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, OUTER_RADIUS * 2, on=(opening_x, opening_y))
s3d.at(plate, z=0)
boss = s3d.tube("Annular boss", OUTER_RADIUS * 2, INNER_RADIUS * 2, BOSS_DEPTH)
s3d.at(boss, x=opening_x, y=opening_y, z=0)