import sand3d as s3d

LENGTH = 116
WIDTH = 42
THICKNESS = 10
LARGE_HOLE_RADIUS = 12.5
LARGE_HOLE_X = 17.5
LARGE_HOLE_Y = 17.5
CORNER_RADIUS = 5
LOWER_LEFT_RADIUS = 17.5
BOSS_RADIUS = 9
HOLE_RADIUS = 4.5
BOSS_HEIGHT = 1

plate = s3d.extrude("Plate", s3d.poly([(-LENGTH/2 + LOWER_LEFT_RADIUS, -WIDTH/2), (LENGTH/2-CORNER_RADIUS, -WIDTH/2), s3d.arc(center=(LENGTH/2-CORNER_RADIUS, -WIDTH/2+CORNER_RADIUS), r=CORNER_RADIUS, start=-90, end=0), (LENGTH/2, WIDTH/2-CORNER_RADIUS), s3d.arc(center=(LENGTH/2-CORNER_RADIUS, WIDTH/2-CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90), (-LENGTH/2+CORNER_RADIUS, WIDTH/2), s3d.arc(center=(-LENGTH/2+CORNER_RADIUS, WIDTH/2-CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=180), (-LENGTH/2, -WIDTH/2+LOWER_LEFT_RADIUS), s3d.arc(center=(-LENGTH/2+LOWER_LEFT_RADIUS, -WIDTH/2+LOWER_LEFT_RADIUS), r=LOWER_LEFT_RADIUS, start=180, end=270)]), THICKNESS)
s3d.hole(plate, 2*LARGE_HOLE_RADIUS, on=(-LENGTH/2+LARGE_HOLE_X, -WIDTH/2+LARGE_HOLE_Y))

hole_centers = [(42, 28.5), (57, 13.5), (72, 28.5), (87, 13.5), (102, 28.5)]
for x, y in hole_centers:
    frame = s3d.Frame((x-LENGTH/2, y-WIDTH/2, THICKNESS))
    boss = s3d.at(s3d.cylinder("Boss", 2*BOSS_RADIUS, BOSS_HEIGHT), on=frame)
    s3d.join(plate, boss)
for x, y in hole_centers:
    s3d.hole(plate, 2*HOLE_RADIUS, on=(x-LENGTH/2, y-WIDTH/2))