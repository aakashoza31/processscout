import sand3d as s3d

WIDTH = 10
HEIGHT = 10
PLATE_THICKNESS = 1
PATTERN_RADIUS = 5
COUNT = 6
STUD_RADIUS = 0.5
STUD_HEIGHT = 0.5

plate = s3d.box("Plate", WIDTH, HEIGHT, PLATE_THICKNESS)
stud = s3d.at(s3d.cylinder("Stud", 2 * STUD_RADIUS, STUD_HEIGHT), z=PLATE_THICKNESS)
studs = s3d.at(stud, on=s3d.ring(COUNT, PATTERN_RADIUS))
s3d.join(plate, studs)