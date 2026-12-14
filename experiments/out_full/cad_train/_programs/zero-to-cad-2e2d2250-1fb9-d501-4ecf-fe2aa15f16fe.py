import sand3d as s3d

LENGTH = 80.0
INNER_DIAMETER = 30.0
WALL_THICKNESS = 10.0
CORRUGATION_AMPLITUDE = 5.0
WAVE_COUNT = 6
CHAMFER_DISTANCE = 0.8
TAB_THICKNESS = 4.0
TAB_WIDTH = 12.0
TAB_DEPTH = 6.0

inner = INNER_DIAMETER / 2
base = inner + WALL_THICKNESS
segment = LENGTH / WAVE_COUNT
rim = CHAMFER_DISTANCE
wave = lambda z: s3d.spline([(base, z), (base + 3.5355, z + segment * 0.146), (base + CORRUGATION_AMPLITUDE, z + segment / 2), (base + 3.5355, z + segment * 0.854), (base, z + segment)])
profile = s3d.poly([
    (inner + rim, 0), (base - rim, 0),
    (base - rim * 0.45, rim * 0.45), (base, rim),
    wave(0), wave(segment), wave(segment * 2), wave(segment * 3), wave(segment * 4), wave(segment * 5),
    (base - rim * 0.45, LENGTH - rim * 0.45), (base - rim, LENGTH),
    (inner + rim, LENGTH), (inner, LENGTH - rim), (inner, rim),
])
bellows = s3d.revolve("Bellows", profile)
