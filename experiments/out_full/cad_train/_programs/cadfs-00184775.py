import sand3d as s3d

LENGTH = 152.4
HEIGHT = 19.05
THICKNESS = 10.16
RAIL_HALF_WIDTH = 1.27
GROOVE_HALF_WIDTH = 0.635
GROOVE_DEPTH = 1.27

section = s3d.poly([
    (-HEIGHT / 2, -THICKNESS / 2),
    ( HEIGHT / 2, -THICKNESS / 2),
    ( HEIGHT / 2, -RAIL_HALF_WIDTH),
    ( HEIGHT / 2 - GROOVE_DEPTH, -RAIL_HALF_WIDTH),
    ( HEIGHT / 2 - GROOVE_DEPTH,  RAIL_HALF_WIDTH),
    ( HEIGHT / 2,  RAIL_HALF_WIDTH),
    ( HEIGHT / 2,  THICKNESS / 2),
    (-HEIGHT / 2,  THICKNESS / 2),
])
bar = s3d.extrude("Grooved bar", section, LENGTH,
                  on=s3d.Frame((-LENGTH / 2, 0, THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1)))