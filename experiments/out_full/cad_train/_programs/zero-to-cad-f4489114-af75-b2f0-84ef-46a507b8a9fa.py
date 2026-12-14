import sand3d as s3d

OUTER_SIZE = 80.0
WALL_THICKNESS = 2.0
TUBE_LENGTH = 100.0
NOTCH_WIDTH = 10.0
NOTCH_DEPTH = 5.0
HOLE_DIAMETER = 5.0
CHAMFER_DISTANCE = 0.5

half = OUTER_SIZE / 2
half_notch = NOTCH_WIDTH / 2
profile = s3d.poly([
    (-half, -half), (-half_notch, -half), (-half_notch, -half + NOTCH_DEPTH),
    (half_notch, -half + NOTCH_DEPTH), (half_notch, -half), (half, -half),
    (half, -half_notch), (half - NOTCH_DEPTH, -half_notch),
    (half - NOTCH_DEPTH, half_notch), (half, half_notch), (half, half),
    (half_notch, half), (half_notch, half - NOTCH_DEPTH),
    (-half_notch, half - NOTCH_DEPTH), (-half_notch, half), (-half, half),
    (-half, half_notch), (-half + NOTCH_DEPTH, half_notch),
    (-half + NOTCH_DEPTH, -half_notch), (-half, -half_notch)
], chamfer=CHAMFER_DISTANCE)
tube = s3d.extrude("Tube", profile, TUBE_LENGTH)
inner_profile = s3d.offset(profile, -WALL_THICKNESS)
inner = s3d.at(s3d.extrude("Cavity", inner_profile, TUBE_LENGTH - 2 * WALL_THICKNESS), z=WALL_THICKNESS)
s3d.cut(tube, inner)
heights = [TUBE_LENGTH / 2 - TUBE_LENGTH / 4, TUBE_LENGTH / 2, TUBE_LENGTH / 2 + TUBE_LENGTH / 4]
for z in heights:
    s3d.hole(tube, HOLE_DIAMETER, on=s3d.Frame((-OUTER_SIZE / 2, 0, z), normal=(1, 0, 0)))
    s3d.hole(tube, HOLE_DIAMETER, on=s3d.Frame((OUTER_SIZE / 2, 0, z), normal=(-1, 0, 0)))
    s3d.hole(tube, HOLE_DIAMETER, on=s3d.Frame((0, OUTER_SIZE / 2, z), normal=(0, -1, 0)))
    s3d.hole(tube, HOLE_DIAMETER, on=s3d.Frame((0, -OUTER_SIZE / 2, z), normal=(0, 1, 0)))