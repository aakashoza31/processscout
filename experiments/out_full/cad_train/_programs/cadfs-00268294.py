import sand3d as s3d
END_SPACING = 40.0
HOLE_SPACING = 20.0
OUTER_RADIUS = 9.5
BOSS_RADIUS = 7.5
HOLE_RADIUS = 5.75
PLATE_THICKNESS = 3.0
BOSS_HEIGHT = 5.0
plate = s3d.extrude("plate", s3d.rect(END_SPACING, 2 * OUTER_RADIUS), PLATE_THICKNESS)
plate = s3d.join(plate, s3d.at(s3d.cylinder("end", 2 * OUTER_RADIUS, PLATE_THICKNESS), x=-END_SPACING / 2), s3d.at(s3d.cylinder("end", 2 * OUTER_RADIUS, PLATE_THICKNESS), x=END_SPACING / 2))
boss = s3d.at(s3d.cylinder("boss", 2 * BOSS_RADIUS, BOSS_HEIGHT), z=PLATE_THICKNESS)
plate = s3d.join(plate, s3d.at(boss, on=s3d.grid(3, 1, HOLE_SPACING)))
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(3, 1, HOLE_SPACING))