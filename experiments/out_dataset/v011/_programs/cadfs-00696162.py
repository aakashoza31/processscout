import sand3d as s3d

LENGTH = 965.2
LEFT_HEIGHT = 215.9
RIGHT_TOP = 412.75
RIGHT_BOTTOM = -196.85
OFFSET = 25.4
THICKNESS = 2

profile = s3d.poly([
    (-LENGTH / 2, -LEFT_HEIGHT - RIGHT_BOTTOM / 2),
    (-LENGTH / 2, LEFT_HEIGHT - (RIGHT_TOP + RIGHT_BOTTOM) / 2),
    (LENGTH / 2, RIGHT_TOP - (RIGHT_TOP + RIGHT_BOTTOM) / 2),
    (LENGTH / 2, RIGHT_BOTTOM - (RIGHT_TOP + RIGHT_BOTTOM) / 2),
])
part = s3d.extrude("ExtrudedSketch", profile, THICKNESS)