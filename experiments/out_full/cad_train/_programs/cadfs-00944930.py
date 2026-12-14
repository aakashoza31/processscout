import sand3d as s3d

WIDTH = 4.7625
LENGTH = 63.5
THICKNESS = 4.7625
LEFT_END_RUN = 8.1
RIGHT_END_RUN = 1.28

bar = s3d.extrude("parametric_bar", s3d.poly([
    (-WIDTH / 2, -LENGTH / 2),
    (WIDTH / 2, -LENGTH / 2 + RIGHT_END_RUN),
    (WIDTH / 2, LENGTH / 2),
    (-WIDTH / 2, LENGTH / 2),
    (-WIDTH / 2, -LENGTH / 2 + LEFT_END_RUN),
]), THICKNESS)