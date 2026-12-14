import sand3d as s3d

WIDTH = 40.0
LENGTH = 2400.0
END_SETBACK = 40.0

bar = s3d.extrude("ParametricBar", s3d.poly([(-LENGTH / 2 + END_SETBACK, -WIDTH / 2), (LENGTH / 2 - END_SETBACK, -WIDTH / 2), (LENGTH / 2, WIDTH / 2), (-LENGTH / 2, WIDTH / 2)]), WIDTH)