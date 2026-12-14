import sand3d as s3d

LENGTH = 387.35
WIDTH = 50.8
END_OFFSET = 19.05
UPPER_WIDTH = WIDTH / 2
DEPTH = 19.05

profile = s3d.poly([
    (0, 0),
    (LENGTH, 0),
    (LENGTH, -UPPER_WIDTH),
    (LENGTH - END_OFFSET, -UPPER_WIDTH),
    (LENGTH - END_OFFSET, -WIDTH),
    (END_OFFSET, -WIDTH),
    (END_OFFSET, -UPPER_WIDTH),
    (0, -UPPER_WIDTH),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)
part = s3d.at(part, x=-LENGTH / 2, y=WIDTH / 2)