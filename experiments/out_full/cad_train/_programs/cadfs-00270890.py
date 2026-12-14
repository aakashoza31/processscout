import sand3d as s3d

LENGTH = 76.2
STEP = 25.4
DEPTH = 50.8

profile = s3d.poly([
    (0, 0),
    (0, LENGTH),
    (-STEP, LENGTH),
    (-STEP, 2 * STEP),
    s3d.arc(through=(-64.84, 39.44), to=(-LENGTH, 0)),
])
part = s3d.extrude("Extruded profile", profile, DEPTH)