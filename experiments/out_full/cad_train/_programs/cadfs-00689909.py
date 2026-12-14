import sand3d as s3d

HALF_WIDTH = 0.4
HALF_HEIGHT = 0.615
ARC_MID_Y = 0.215
ARC_RADIUS = HALF_WIDTH
EXTRUSION_DEPTH = 1.6 + 70e-3
EXTRUSION_OFFSET = 25

profile = s3d.poly([
    (-HALF_WIDTH, -HALF_HEIGHT),
    (HALF_WIDTH, -HALF_HEIGHT),
    (HALF_WIDTH, HALF_HEIGHT),
    s3d.arc(center=(0, HALF_HEIGHT), r=ARC_RADIUS, start=0, end=-180),
    (-HALF_WIDTH, HALF_HEIGHT),
])
part = s3d.extrude("ExtrudedSketch", profile, EXTRUSION_DEPTH)