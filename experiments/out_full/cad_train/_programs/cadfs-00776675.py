import sand3d as s3d

OUTER_LENGTH = 85.0
OUTER_WIDTH = 45.0
OUTER_HEIGHT = 28.0
WALL = 2.5
BASE_THICKNESS = 3.0
CORNER_RADIUS = 2.0
SQUARE_HOLE_WIDTH = 3.5
SQUARE_HOLE_HEIGHT = 3.0
SQUARE_HOLE_CENTER_Z = 18.475
ROUND_HOLE_RADIUS = 5.75
ROUND_HOLE_X = 32.25

tray = s3d.extrude("tray", s3d.rect(OUTER_LENGTH, OUTER_WIDTH, r=CORNER_RADIUS), OUTER_HEIGHT)
cavity = s3d.extrude("cavity", s3d.rect(OUTER_LENGTH - 2 * WALL, OUTER_WIDTH - 2 * WALL), OUTER_HEIGHT - BASE_THICKNESS + 2)
s3d.cut(tray, s3d.at(cavity, z=BASE_THICKNESS))

side_openings = s3d.box("side square opening", SQUARE_HOLE_WIDTH, WALL + 1.0, SQUARE_HOLE_HEIGHT)
side_openings = s3d.at(side_openings, z=SQUARE_HOLE_CENTER_Z - SQUARE_HOLE_HEIGHT / 2)
s3d.cut(tray, s3d.at(s3d.copy(side_openings), y=-(OUTER_WIDTH / 2 + 0.5)), s3d.at(side_openings, y=OUTER_WIDTH / 2 + 0.5))

end_openings = s3d.box("end square opening", WALL + 1.0, SQUARE_HOLE_WIDTH, SQUARE_HOLE_HEIGHT)
end_openings = s3d.at(end_openings, z=SQUARE_HOLE_CENTER_Z - SQUARE_HOLE_HEIGHT / 2)
s3d.cut(tray, s3d.at(s3d.copy(end_openings), x=-(OUTER_LENGTH / 2 + 0.5)), s3d.at(end_openings, x=OUTER_LENGTH / 2 + 0.5))

s3d.hole(tray, ROUND_HOLE_RADIUS * 2, on=s3d.Frame((ROUND_HOLE_X, 0, OUTER_HEIGHT / 2), normal=(0, 1, 0)))