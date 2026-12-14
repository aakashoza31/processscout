import sand3d as s3d

LENGTH = 50.8
FEATURE_DEPTH = 25.4
FEATURE_RADIUS = 12.7
SQUARE_WIDTH = 25.4

body = s3d.box("Part", LENGTH, LENGTH, LENGTH)
top_boss = s3d.at(s3d.cylinder("round boss", FEATURE_RADIUS * 2, FEATURE_DEPTH), z=LENGTH)
bottom_boss = s3d.at(s3d.box("square boss", SQUARE_WIDTH, SQUARE_WIDTH, FEATURE_DEPTH), z=-FEATURE_DEPTH)
s3d.join(body, top_boss, bottom_boss)
s3d.hole(body, FEATURE_RADIUS * 2, on=s3d.Frame((0, 0, LENGTH / 2), normal=(1, 0, 0)))